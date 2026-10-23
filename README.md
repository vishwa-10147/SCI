# Sensor Confidence Index (SCI)

### An Intelligent Framework for Dynamic Sensor Quality Assessment in Autonomous Vehicle Perception

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue.svg)](https://www.python.org/)
[![Jupyter](https://img.shields.io/badge/Jupyter-Notebooks-orange.svg)](https://jupyter.org/)
[![Dataset](https://img.shields.io/badge/Dataset-KITTI%20Raw-green.svg)](https://www.cvlibs.net/datasets/kitti/raw_data.php)

> **Author:** K. Vishwa (Kokkireni Vishwa) · Department of Computer Science and Engineering, Mahatma Gandhi Institute of Technology (A), Hyderabad, India
> **Guide:** Dr. P. Poornima, Assistant Professor, Department of CSE, MGIT

---

## Overview

Autonomous vehicles fuse **GPS, IMU and camera** data, but each sensor's reliability changes from moment to moment:
- GPS suffers from multipath and lost satellites.
- The IMU drifts.
- The camera blurs or is badly lit.

Conventional EKF fusion assumes every sensor is equally and permanently reliable.

**SCI** measures each sensor's quality on every frame and turns it into a normalized confidence score in `[0, 1]`. It then converts those confidences into adaptive fusion weights. The weights scale the measurement covariance of an Adaptive Extended Kalman Filter (AEKF), so degraded sensors automatically count for less.

This repository contains:
- the 13 notebooks that implement the pipeline on **KITTI Raw**;
- the paper;
- the figures;
- technical documentation.

---

## Highlights

- **Sensor Quality Metrics (SQM):**
  - 5 GPS metrics: position, velocity and satellite quality, plus position-mode and velocity-mode quality.
  - 3 IMU metrics: acceleration stability, gyroscope stability and jerk quality.
  - 4 camera metrics: blur, brightness, contrast and edge density.
- **Sensor Confidence Index:** a weighted sum of the normalized metrics gives each sensor a confidence in `[0, 1]`.
- **Adaptive Weight Estimation (AWE):** `w_s = C_s / Σ C`, so the weights always sum to 1.
- **Adaptive EKF:** the measurement covariance is `R_k = diag(1/w_GPS, 1/w_GPS, 1/w_IMU, 1/w_IMU, 1/w_IMU)`, so a low-confidence sensor gets a large variance.
- **Full notebook pipeline:**
  - dataset validation;
  - SQM, SCI, AWE and the AEKF;
  - a baseline EKF and a comparison against it;
  - statistics and paper assets.

---

## Architecture

| High-level architecture | Data flow diagram |
|:---:|:---:|
| ![Architecture](Figures/paper-1-HightLevelArch.png) | ![DFD](Figures/DFD-PAPER-1.png) |

```mermaid
flowchart LR
    A[KITTI Raw<br/>GPS · IMU · Camera] --> B[Dataset validation<br/>& preparation]
    B --> C1[GPS SQM]
    B --> C2[IMU SQM]
    B --> C3[Camera SQM]
    C1 --> D[Sensor Confidence Index]
    C2 --> D
    C3 --> D
    D --> E[Adaptive Weight Estimation]
    E --> F["Adaptive R_k = R / w"]
    F --> G[Adaptive EKF]
    G --> H[Evaluation vs. standard EKF]
```

---

## Method

| Stage | Formula / rule | Notebook |
|---|---|---|
| SQM normalization | `normalize_high` if larger is better, `normalize_low` if smaller is better, to `[0, 1]` | 03 |
| GPS confidence | `0.30·pos + 0.25·vel + 0.20·sat + 0.15·pos_mode + 0.10·vel_mode` | 04 |
| IMU confidence | `0.40·acc_stab + 0.35·gyro_stab + 0.25·jerk` | 04 |
| Camera confidence | `0.35·blur + 0.25·edge + 0.20·brightness + 0.20·contrast` | 04 |
| Adaptive weights | `w_s = C_s / (C_GPS + C_IMU + C_cam)` | 05 |
| AEKF | state `[x, y, vx, vy, yaw]`, `Q = diag(0.10, 0.10, 0.05, 0.05, 0.01)`, `R_k` from the weights | 06 |

See [`docs/DOCUMENTATION.md`](docs/DOCUMENTATION.md) for the equations, the input and output of every notebook, and the data paths.

---

## Results

### Dataset validation

All 9 synchronized `2011_09_26` drives pass validation, with 0 missing frames. The analysis pipeline runs on **drive 0022** (800 frames).

### Adaptive EKF vs. standard EKF (drive 0022)

| Metric | Standard EKF | Adaptive EKF (SCI) |
|---|---:|---:|
| RMSE x (m) | **0.176** | 0.203 |
| RMSE y (m) | **0.189** | 0.210 |
| RMSE vx (m/s) | **0.336** | 0.521 |
| RMSE vy (m/s) | **0.246** | 0.372 |
| RMSE yaw | **0.594** | 1.100 |

**What these results mean:**

- The SCI and AWE modules behave as intended:
  - The confidence of each sensor changes frame by frame.
  - The camera weight drops during visual degradation, around frames 180–220 and 700–740.
  - The IMU and GPS then take a larger share of the weight.
- On error metrics, however, this first-stage evaluation does **not** show an improvement over the fixed-covariance EKF. There are two reasons:
  - **The reference is not independent.** The filter's measurement and its reference both come from the OXTS solution.
  - **No degradation is injected,** so adaptive trust has nothing to gain.

The follow-up project **[CAMSF](https://github.com/vishwa-10147/CAMSF)** fixes both issues:
- It adds seeded GPS degradation, keeps the pristine OXTS trajectory as ground truth and uses a fixed-noise baseline.
- With these changes, the confidence-driven EKF improves RMSE in **8 of 9 drives** (by up to **15.8 %**).

---

## Repository structure

```
SCI/
├── README.md
├── requirements.txt
├── paper/
│   ├── SCI_Paper.pdf              # Research paper
│   ├── SCI_Paper.docx             # Research paper, editable
│   └── SCI_References.docx        # Reference list
├── docs/
│   └── DOCUMENTATION.md           # Technical documentation
├── Notebooks/                     # 13 pipeline notebooks (run in order)
│   ├── 01_Dataset_Validation.ipynb
│   ├── 02_Raw_Data_Preparation.ipynb
│   ├── 02A_OXTS_Inspection.ipynb
│   ├── 03_Sensor_Quality_Metrics_(SQM).ipynb
│   ├── 04_Sensor_Confidence_Index_(SCI).ipynb
│   ├── 05_Adaptive_Weight_Estimation_(AWE).ipynb
│   ├── 06_Adaptive_Extended_Kalman_Filter_(AEKF).ipynb
│   ├── 07_Performance_Evaluation.ipynb
│   ├── 08_Standard_EKF_Baseline.ipynb
│   ├── 09_Comparative_Performance_Analysis.ipynb
│   ├── 10_Publication_Figures.ipynb
│   ├── 11_Statistical_Analysis.ipynb
│   └── 12_Paper_Assets_Generator.ipynb
├── Figures/                       # Architecture, DFD, internal flow and paper figures (Fig 1–12)
├── Results/                       # (empty) generated outputs are written outside the repo
└── reference_papers/              # Base paper: Mitigating GPS spoofing in AVS
```

---

## Getting started

```bash
git clone https://github.com/vishwa-10147/SCI.git
cd SCI
pip install -r requirements.txt
jupyter lab
```

1. Download the KITTI Raw `2011_09_26` synchronized drives and their OXTS data from <https://www.cvlibs.net/datasets/kitti/raw_data.php>.
2. In the first cell of each notebook, set `KITTI_ROOT` to your KITTI folder and `PROJECT` to the folder where generated data should go. Both default to `D:\Research\...`.
3. Run the notebooks `01` → `12` in order. Each one writes CSVs to `PROJECT/ProcessedData/`, and the next one reads them.

---

## Paper and documentation

| Document | Link |
|---|---|
| Paper — *Sensor Confidence Index (SCI): An Intelligent Framework for Dynamic Sensor Quality Assessment in Autonomous Vehicle Perception* | [`paper/SCI_Paper.pdf`](paper/SCI_Paper.pdf) · [`.docx`](paper/SCI_Paper.docx) |
| References | [`paper/SCI_References.docx`](paper/SCI_References.docx) |
| Technical documentation | [`docs/DOCUMENTATION.md`](docs/DOCUMENTATION.md) |
| Base paper | [`reference_papers/`](reference_papers/) |

---

## Research series

| # | Project | Focus |
|---|---|---|
| 1 | **SCI** (this repo) | Sensor quality metrics and confidence index |
| 2 | [CAMSF](https://github.com/vishwa-10147/CAMSF) | Confidence-driven adaptive fusion and ML reliability prediction |
| 3 | [CPL](https://github.com/vishwa-10147/CPL) | Temporal prediction of future localization reliability and risk-aware decisions |
| — | [PLD](https://github.com/vishwa-10147/PLD) | Interactive dashboard for the research series |

---

## Citation

```bibtex
@article{vishwa2026sci,
  title  = {Sensor Confidence Index (SCI): An Intelligent Framework for Dynamic Sensor Quality Assessment in Autonomous Vehicle Perception},
  author = {Vishwa, K.},
  institution = {Department of Computer Science and Engineering, Mahatma Gandhi Institute of Technology (A), Hyderabad},
  year   = {2026}
}
```

**Contact:** K. Vishwa · [vishwa9821@gmail.com](mailto:vishwa9821@gmail.com)
