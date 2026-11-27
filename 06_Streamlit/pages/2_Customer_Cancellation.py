from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st


st.set_page_config(
    page_title="Customer Cancellation | Retail360",
    page_icon="👥",
    layout="wide"
)


BASE_DIR = Path(__file__).resolve().parent.parent

CUSTOMER_FILE = (
    BASE_DIR
    / "data"
    / "Retail360_Customer_Cancellation_Profile.xlsx"
)


@st.cache_data
def load_data():
    segment_summary = pd.read_excel(
        CUSTOMER_FILE,
        sheet_name="Segment_Summary",
        engine="openpyxl"
    )

    eligible_customers = pd.read_excel(
        CUSTOMER_FILE,
        sheet_name="Eligible_Customers",
        engine="openpyxl"
    )

    return segment_summary, eligible_customers


segment_summary, eligible_customers = load_data()


st.title("Customer Cancellation Explorer")

st.write(
    """
    Explore customer cancellation behavior across frequency,
    financial intensity, and absolute cancellation value.
    """
)


high_all_three = segment_summary.loc[
    segment_summary[
        "CancellationRiskSegment"
    ] == "High on all 3 dimensions"
].iloc[0]


kpi1, kpi2, kpi3 = st.columns(3)

with kpi1:
    st.metric(
        "Eligible Customers",
        f"{len(eligible_customers):,}"
    )

with kpi2:
    st.metric(
        "High on All 3 Dimensions",
        f"{int(high_all_three['Customers']):,}"
    )

with kpi3:
    st.metric(
        "Share of Eligible Customers",
        f"{high_all_three['PercentOfEligibleCustomers']:.2f}%"
    )


st.caption(
    "Eligibility requires at least 5 unique invoices, "
    "at least 20 transaction lines, and positive observed revenue."
)

st.divider()


segment_options = segment_summary[
    "CancellationRiskSegment"
].tolist()

selected_segment = st.selectbox(
    "Cancellation risk segment",
    options=[
        "All eligible customers",
        *segment_options
    ]
)


if selected_segment == "All eligible customers":
    filtered_customers = eligible_customers.copy()
else:
    filtered_customers = eligible_customers[
        eligible_customers[
            "CancellationRiskSegment"
        ] == selected_segment
    ].copy()

chart_data = filtered_customers.copy()

display_columns = {
    "CustomerID": "Customer ID",
    "TransactionLines": "Transaction Lines",
    "UniqueInvoices": "Unique Invoices",
    "CancellationLines": "Cancellation Lines",
    "CancellationValue": "Cancellation Value",
    "GrossPositiveRevenue": "Positive Revenue",
    "NetRevenue": "Net Revenue",
    "CancellationLineRate": "Cancellation Line Rate",
    "CancellationValueRate": "Cancellation Value Rate",
    "CancellationRiskSegment": "Cancellation Risk Segment"
}


available_columns = [
    column
    for column in display_columns
    if column in filtered_customers.columns
]


filtered_customers = (
    filtered_customers[
        available_columns
    ]
    .rename(
        columns=display_columns
    )
)

st.subheader("Customer Results")

st.write(
    f"Customers available: **{len(filtered_customers):,}**"
)

fig = px.scatter(
    chart_data,
    x="CancellationLineRate",
    y="CancellationValueRate",
    size="CancellationValue",
    color="CancellationRiskSegment",
    hover_data={
        "CustomerID": True,
        "TransactionLines": True,
        "UniqueInvoices": True,
        "CancellationLines": True,
        "CancellationValue": ":.2f",
        "CancellationLineRate": ":.2%",
        "CancellationValueRate": ":.2%"
    },
    labels={
        "CancellationLineRate": "Cancellation Line Rate",
        "CancellationValueRate": "Cancellation Value Rate",
        "CancellationValue": "Cancellation Value",
        "CancellationRiskSegment": "Risk Segment"
    },
    title="Customer Cancellation Profile"
)

fig.update_xaxes(
    tickformat=".0%"
)

fig.update_yaxes(
    tickformat=".0%"
)

fig.update_layout(
    legend_title_text="Risk Segment"
)

st.plotly_chart(
    fig,
    width="stretch"
)

st.dataframe(
    filtered_customers,
    width="stretch",
    hide_index=True,
    column_config={
        "Cancellation Value": st.column_config.NumberColumn(
            format="£%.2f"
        ),
        "Positive Revenue": st.column_config.NumberColumn(
            format="£%.2f"
        ),
        "Net Revenue": st.column_config.NumberColumn(
            format="£%.2f"
        ),
        "Cancellation Line Rate": st.column_config.NumberColumn(
            format="percent"
        ),
        "Cancellation Value Rate": st.column_config.NumberColumn(
            format="percent"
        )
    }
)