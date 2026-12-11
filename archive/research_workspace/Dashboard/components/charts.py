import plotly.express as px
import plotly.graph_objects as go


def create_line_chart(df, x, y, title, labels=None):
    fig = px.line(df, x=x, y=y, title=title, labels=labels)
    fig.update_layout(template="plotly_dark", paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)")
    fig.update_xaxes(showgrid=False, zeroline=False)
    fig.update_yaxes(showgrid=True, gridcolor="rgba(255,255,255,0.08)")
    return fig


def create_area_chart(df, x, y, title, labels=None):
    fig = px.area(df, x=x, y=y, title=title, labels=labels)
    fig.update_layout(template="plotly_dark", paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)")
    return fig


def create_gauge(value, title, min_value=0, max_value=1):
    fig = go.Figure(go.Indicator(
        mode="gauge+number+delta",
        value=value,
        title={"text": title, "font": {"size": 18}},
        gauge={
            "axis": {"range": [min_value, max_value], "visible": True},
            "bar": {"color": "#38bdf8"},
            "bgcolor": "rgba(255,255,255,0.05)",
            "borderwidth": 1,
            "bordercolor": "rgba(255,255,255,0.08)"
        }
    ))
    fig.update_layout(margin=dict(t=40, b=0, l=0, r=0), paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)")
    return fig


def create_pie_chart(values, labels, title):
    fig = px.pie(values=values, names=labels, title=title, hole=0.45)
    fig.update_traces(textposition="inside", textinfo="percent+label")
    fig.update_layout(template="plotly_dark", paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)")
    return fig


def create_bar_chart(df, x, y, title, labels=None):
    fig = px.bar(df, x=x, y=y, title=title, labels=labels)
    fig.update_layout(template="plotly_dark", paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)")
    fig.update_xaxes(showgrid=False, zeroline=False)
    return fig


def create_scatter_trajectory(df, x, y, color=None, title=None):
    fig = px.scatter(df, x=x, y=y, color=color, title=title, labels={x: "X (m)", y: "Y (m)"})
    fig.update_traces(mode="markers+lines")
    fig.update_layout(template="plotly_dark", paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)")
    fig.update_xaxes(showgrid=True, zeroline=False, gridcolor="rgba(255,255,255,0.08)")
    fig.update_yaxes(showgrid=True, zeroline=False, gridcolor="rgba(255,255,255,0.08)")
    return fig
