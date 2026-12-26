
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go


# ==================================================
# PAYTRACK CHART THEME
# ==================================================

CHART_BACKGROUND = "#111A35"
PAPER_BACKGROUND = "#080F20"
TEXT_COLOR = "#F5F7FF"
MUTED_COLOR = "#AAB8D8"

CHART_COLORS = [
    "#7966FF",
    "#38BDF8",
    "#20D6A2",
    "#F59E0B",
    "#EC4899",
    "#A78BFA",
    "#FB7185",
    "#14B8A6"
]


def apply_chart_theme(fig, title=None):

    fig.update_layout(
        title=dict(
            text=title,
            font=dict(
                size=19,
                color=TEXT_COLOR,
                family="Arial"
            ),
            x=0.02,
            xanchor="left"
        ),

        paper_bgcolor=PAPER_BACKGROUND,
        plot_bgcolor=CHART_BACKGROUND,

        font=dict(
            family="Arial",
            color=TEXT_COLOR,
            size=12
        ),

        margin=dict(
            l=25,
            r=25,
            t=65,
            b=35
        ),

        hoverlabel=dict(
            bgcolor="#202B4A",
            font_color="#FFFFFF",
            bordercolor="#7966FF"
        ),

        legend=dict(
            bgcolor="rgba(0,0,0,0)",
            font=dict(color=TEXT_COLOR)
        ),

        height=380
    )

    fig.update_xaxes(
        showgrid=False,
        zeroline=False,
        color=MUTED_COLOR,
        title_font_color=TEXT_COLOR
    )

    fig.update_yaxes(
        showgrid=True,
        gridcolor="#29365B",
        zeroline=False,
        color=MUTED_COLOR,
        title_font_color=TEXT_COLOR
    )

    return fig


# ==================================================
# CATEGORY SPENDING DONUT CHART
# ==================================================

def category_spending_chart(data):

    if data is None or data.empty:
        return None

    required = {"category", "amount"}

    if not required.issubset(data.columns):
        return None

    category_data = (
        data.groupby("category", as_index=False)["amount"]
        .sum()
    )

    if category_data.empty:
        return None

    fig = px.pie(
        category_data,
        names="category",
        values="amount",
        hole=0.62,
        color_discrete_sequence=CHART_COLORS
    )

    fig.update_traces(
        textposition="inside",
        textinfo="percent",
        marker=dict(
            line=dict(
                color=CHART_BACKGROUND,
                width=3
            )
        ),
        hovertemplate=(
            "<b>%{label}</b><br>"
            "Amount: ₹%{value:,.2f}<br>"
            "Share: %{percent}"
            "<extra></extra>"
        )
    )

    return apply_chart_theme(
        fig,
        "Category-wise Spending"
    )


# ==================================================
# MONTHLY SPENDING BAR CHART
# ==================================================

def monthly_spending_chart(data):

    if data is None or data.empty:
        return None

    required = {"month", "amount"}

    if not required.issubset(data.columns):
        return None

    monthly_data = (
        data.groupby("month", as_index=False)["amount"]
        .sum()
    )

    if monthly_data.empty:
        return None

    fig = px.bar(
        monthly_data,
        x="month",
        y="amount",
        color_discrete_sequence=["#7966FF"]
    )

    fig.update_traces(
        marker=dict(
            line=dict(
                color="#A78BFA",
                width=1
            ),
            cornerradius=7
        ),
        hovertemplate=(
            "<b>%{x}</b><br>"
            "Spending: ₹%{y:,.2f}"
            "<extra></extra>"
        )
    )

    fig.update_layout(
        showlegend=False,
        xaxis_title="Month",
        yaxis_title="Total Spending (₹)"
    )

    return apply_chart_theme(
        fig,
        "Monthly Spending Analysis"
    )


# ==================================================
# PAYMENT MODE CHART
# ==================================================

def payment_mode_chart(data):

    if data is None or data.empty:
        return None

    required = {"payment_mode", "amount"}

    if not required.issubset(data.columns):
        return None

    payment_data = (
        data.groupby("payment_mode", as_index=False)["amount"]
        .sum()
    )

    if payment_data.empty:
        return None

    fig = px.bar(
        payment_data,
        x="payment_mode",
        y="amount",
        color="payment_mode",
        color_discrete_sequence=CHART_COLORS
    )

    fig.update_traces(
        hovertemplate=(
            "<b>%{x}</b><br>"
            "Amount: ₹%{y:,.2f}"
            "<extra></extra>"
        )
    )

    fig.update_layout(
        showlegend=False,
        xaxis_title="Payment Method",
        yaxis_title="Total Amount (₹)"
    )

    return apply_chart_theme(
        fig,
        "Payment Mode Analysis"
    )


# ==================================================
# MODULE TEST
# ==================================================

if __name__ == "__main__":

    print("PAYTRACK VISUALIZATION MODULE")
    print("Professional chart theme loaded successfully!")
