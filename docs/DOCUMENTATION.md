# SCI Framework — Technical Documentation

This document describes how the Sensor Confidence Index (SCI) pipeline in this repository works. It covers the data it expects, what each notebook computes and the files it writes, the formulas and weights the notebooks actually use, and the evaluation results with their limitations.

For the full research write-up, see the paper: [`paper/SCI_Paper.pdf`](../paper/SCI_Paper.pdf).

---

## 1. Overview

The framework estimates, frame by frame, how reliable each of three sensors is:

| Sensor | Source in KITTI Raw |
|---|---|
| GPS | OXTS packets: position, velocity, accuracy, satellites, navigation/velocity modes |
| IMU | OXTS packets: linear acceleration and angular rate |
| Camera | `image_02` left colour camera frames |

The pipeline has five stages:

```
Dataset validation → Raw data preparation → Sensor Quality Metrics (SQM)
      → Sensor Confidence Index (SCI) → Adaptive Weight Estimation (AWE)
      → Adaptive Extended Kalman Filter (AEKF) → Evaluation vs. standard EKF
```

---

## 2. Data

* **Dataset:** KITTI Raw, recording date `2011_09_26`.
* **Validation:** notebook 01 checks all 9 synchronized drives. Every drive passes with 0 missing frames:

| Drive | Images | GPS+IMU packets | Missing | Status |
|---|---:|---:|---:|---|
| 0001 | 108 | 108 | 0 | PASS |
| 0002 | 77 | 77 | 0 | PASS |
| 0005 | 154 | 154 | 0 | PASS |
| 0009 | 447 | 447 | 0 | PASS |
| 0011 | 233 | 233 | 0 | PASS |
| 0015 | 297 | 297 | 0 | PASS |
| 0018 | 270 | 270 | 0 | PASS |
| 0020 | 86 | 86 | 0 | PASS |
| 0022 | 800 | 800 | 0 | PASS |

* **Drive used:** the SQM → AEKF pipeline is run on **drive 0022** (800 frames).

### Paths used by the notebooks

The notebooks currently use absolute Windows paths. Edit the first configuration cell of each notebook to match your machine:

| Variable | Default in notebooks | Meaning |
|---|---|---|
| `KITTI_ROOT` | `D:\Research\Datasets\KITTI` | KITTI Raw root (contains `2011_09_26/`) |
| `PROJECT` | `D:\Research` | Working root for generated data |
| `PROJECT / "ProcessedData"` | | Intermediate CSVs (metrics, confidence, weights, trajectories) |
| `PROJECT / "Figures"` | | Generated figures |
| `PROJECT / "Statistics"` | | Statistical analysis outputs |
| `PROJECT / "PaperAssets"` | | Tables and captions for the manuscript |

Generated data is **not** committed. The `Results/` folder in this repository is empty.

---

## 3. Notebook guide

| # | Notebook | Input | Output |
|---|---|---|---|
| 01 | `01_Dataset_Validation.ipynb` | KITTI Raw drives | Validation table: completeness, synchronization, missing frames |
| 02 | `02_Raw_Data_Preparation.ipynb` | Validated drive | Cleaned, frame-aligned GPS / IMU / camera table |
| 02A | `02A_OXTS_Inspection.ipynb` | OXTS packets | Inspection of OXTS fields and the navigation trajectory |
| 03 | `03_Sensor_Quality_Metrics_(SQM).ipynb` | Prepared data | Normalized GPS / IMU / camera quality metrics |
| 04 | `04_Sensor_Confidence_Index_(SCI).ipynb` | SQM table | `sensor_confidence.csv`: per-sensor confidence |
| 05 | `05_Adaptive_Weight_Estimation_(AWE).ipynb` | `sensor_confidence.csv` | `adaptive_sensor_weights.csv` |
| 06 | `06_Adaptive_Extended_Kalman_Filter_(AEKF).ipynb` | State table + weights | AEKF estimated trajectory |
| 07 | `07_Performance_Evaluation.ipynb` | AEKF output | RMSE / MAE for x, y, vx, vy, yaw |
| 08 | `08_Standard_EKF_Baseline.ipynb` | State table | Fixed-covariance EKF trajectory |
| 09 | `09_Comparative_Performance_Analysis.ipynb` | Both filters | Comparison table + improvement % |
| 10 | `10_Publication_Figures.ipynb` | All outputs | Paper figures |
| 11 | `11_Statistical_Analysis.ipynb` | Comparison | `Improvement.csv`, `Improvement.png` |
| 12 | `12_Paper_Assets_Generator.ipynb` | All outputs | Tables and captions for the manuscript |

Run the notebooks in numeric order. Each one reads the CSV that the previous one writes into `ProcessedData/`.

---

## 4. Sensor Quality Metrics (notebook 03)

Every metric is normalized to `[0, 1]`:

* `normalize_high` is used when a larger raw value is better.
* `normalize_low` is used when a smaller raw value is better (for example noise, error or standard deviation).

| Sensor | Metric | Meaning |
|---|---|---|
| GPS | Position quality | Reported position accuracy (lower error → higher quality) |
| GPS | Velocity quality | Reported velocity accuracy |
| GPS | Satellite quality | Number of satellites in use |
| GPS | Position-mode quality | Receiver position solution mode |
| GPS | Velocity-mode quality | Receiver velocity solution mode |
| IMU | Acceleration stability | `normalize_low` of the acceleration standard deviation |
| IMU | Gyroscope stability | `normalize_low` of the angular-rate standard deviation |
| IMU | Jerk quality | Consistency of the derivative of acceleration |
| Camera | Blur quality | Variance of the Laplacian (sharpness) |
| Camera | Brightness quality | Mean intensity |
| Camera | Contrast quality | Intensity standard deviation |
| Camera | Edge-density quality | Fraction of edge pixels |

---

## 5. Sensor Confidence Index (notebook 04)

Each sensor's confidence is a weighted sum of its normalized metrics. The weights for each sensor sum to 1:

$$C_s(k) = \sum_i \alpha_{s,i}\, \bar Q_{s,i}(k), \qquad \sum_i \alpha_{s,i} = 1$$

| Sensor | Weights used in the notebook |
|---|---|
| GPS | position 0.30 · velocity 0.25 · satellites 0.20 · position mode 0.15 · velocity mode 0.10 |
| IMU | acceleration stability 0.40 · gyroscope stability 0.35 · jerk 0.25 |
| Camera | blur 0.35 · edge density 0.25 · brightness 0.20 · contrast 0.20 |

---

## 6. Adaptive Weight Estimation (notebook 05)

The confidences are normalized across the three sensors for every frame:

$$w_s(k) = \frac{C_s(k)}{C_\text{GPS}(k) + C_\text{IMU}(k) + C_\text{cam}(k)}, \qquad \sum_s w_s(k) = 1$$

The notebook checks that `weight_sum` equals 1 for every frame.

---

## 7. Adaptive EKF (notebook 06) and baseline (notebook 08)

* **State:** `x = [x, y, vx, vy, yaw]`, using a constant-velocity transition `F` with time step `dt`.
* **Process noise:** `Q = diag(0.10, 0.10, 0.05, 0.05, 0.01)`.
* **Measurement:** `z = [x, y, vx, vy, yaw]` from the prepared OXTS state, with `H = I₅`.
* **Adaptive measurement covariance:** the noise grows as a sensor's weight shrinks:

$$R_k = \mathrm{diag}\!\left(\tfrac{1}{w_\text{GPS}},\ \tfrac{1}{w_\text{GPS}},\ \tfrac{1}{w_\text{IMU}},\ \tfrac{1}{w_\text{IMU}},\ \tfrac{1}{w_\text{IMU}}\right)$$

* **Baseline:** the standard EKF (notebook 08) uses the same model with a fixed `R`.

---

## 8. Results (drive 0022)

These numbers are reproduced from the outputs of notebooks 07 and 09:

| Metric | Standard EKF | Adaptive EKF (SCI) | Change |
|---|---:|---:|---:|
| RMSE x (m) | 0.176 | 0.203 | −15.1 % |
| RMSE y (m) | 0.189 | 0.210 | −10.8 % |
| RMSE vx (m/s) | 0.336 | 0.521 | −55.0 % |
| RMSE vy (m/s) | 0.246 | 0.372 | −51.2 % |
| RMSE yaw | 0.594 | 1.100 | −85.3 % |
| MAE x (m) | 0.141 | 0.158 | −11.9 % |
| MAE y (m) | 0.139 | 0.146 | −5.0 % |

A negative change means the adaptive EKF had a **higher** error than the standard EKF.

**How to read these results:**

* In this first-stage evaluation the SCI-weighted filter does **not** beat the fixed-covariance EKF on error metrics.
* What it does show is the intended *behaviour*:
  * The confidence profiles change frame by frame.
  * The camera weight drops around frames 180–220 and 700–740.
  * The IMU and GPS take a larger share of the weight when the camera is degraded.
* Two reasons for the result:
  * **The reference is not independent.** The measurement and the reference both come from the same OXTS solution, so the comparison measures smoothing rather than robustness.
  * **No sensor degradation is injected,** so there is no situation where adaptive trust could pay off.

These issues are addressed in the follow-up project **[CAMSF](https://github.com/vishwa-10147/CAMSF)**:

* seeded GPS degradation, with pristine OXTS kept as independent ground truth;
* a fixed-noise baseline;
* evaluation on all 9 drives;
* a confidence-driven EKF that improves RMSE in 8 of the 9 drives.

---

## 9. Reproducing

```bash
pip install -r requirements.txt
jupyter lab
# open Notebooks/, set KITTI_ROOT / PROJECT in the first cell, then run 01 → 12 in order
```

---

## 10. Related work in this research series

| Project | Repository | Contribution |
|---|---|---|
| SCI (this repo) | `vishwa-10147/SCI` | Sensor quality metrics + confidence index + SCI-weighted AEKF |
| CAMSF | `vishwa-10147/CAMSF` | Confidence-driven adaptive fusion with honest degradation experiments + ML reliability prediction |
| CPL | `vishwa-10147/CPL` | Temporal (LSTM/GRU/Transformer) prediction of future localization reliability + risk-aware decisions |
| PLD | `vishwa-10147/PLD` | Streamlit dashboard that replays KITTI and visualizes the confidence-driven pipeline |
