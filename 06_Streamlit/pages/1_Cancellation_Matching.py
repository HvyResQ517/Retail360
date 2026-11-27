from pathlib import Path

import pandas as pd
import streamlit as st


st.set_page_config(
    page_title="Cancellation Matching | Retail360",
    page_icon="🔄",
    layout="wide"
)


BASE_DIR = Path(__file__).resolve().parent.parent

CANCELLATION_FILE = (
    BASE_DIR
    / "data"
    / "Retail360_Cancellation_Matching_Results.xlsx"
)


@st.cache_data
def load_data():
    summary = pd.read_excel(
        CANCELLATION_FILE,
        sheet_name="Summary",
        engine="openpyxl"
    )

    exact = pd.read_excel(
        CANCELLATION_FILE,
        sheet_name="Exact_Matches",
        engine="openpyxl"
    )

    partial = pd.read_excel(
        CANCELLATION_FILE,
        sheet_name="Partial_Matches",
        engine="openpyxl"
    )

    return summary, exact, partial


summary, exact_matches, partial_matches = load_data()


st.title("Cancellation Matching Explorer")

st.write(
    """
    Explore the higher-confidence transaction candidates identified
    by Retail360's Python cancellation-matching analysis.
    """
)


combined_match = summary.loc[
    summary["MatchType"]
    == "Combined within 30 days"
].iloc[0]


kpi1, kpi2, kpi3 = st.columns(3)

with kpi1:
    st.metric(
        "Candidate-Matched Lines",
        f"{int(combined_match['MatchedRows']):,}"
    )

with kpi2:
    st.metric(
        "Matched Cancellation Value",
        f"£{combined_match['AbsoluteCancellationValue']:,.0f}"
    )

with kpi3:
    st.metric(
        "Matchable Value Coverage",
        f"{combined_match['PercentOfMatchableValue']:.1f}%"
    )


st.caption(
    "Higher-confidence candidates use a 30-day window. "
    "Matches are rule-based candidate relationships rather than "
    "confirmed invoice lineage."
)

st.divider()


match_type = st.radio(
    "Match type",
    options=[
        "Exact",
        "Partial"
    ],
    horizontal=True
)


if match_type == "Exact":
    selected_data = exact_matches.copy()
    selected_label = "Exact Matches"

    display_columns = {
        "InvoiceNo_cancel": "Cancellation Invoice",
        "InvoiceDate_cancel": "Cancellation Date",
        "InvoiceNo_standard": "Candidate Source Invoice",
        "InvoiceDate_standard": "Source Date",
        "CustomerID": "Customer ID",
        "StockCode": "Stock Code",
        "Description": "Description",
        "CancelledQuantity": "Cancelled Quantity",
        "AbsoluteCancellationValue": "Cancellation Value",
        "HoursToCancellation": "Hours to Cancellation"
    }

else:
    selected_data = partial_matches.copy()
    selected_label = "Partial Matches"

    display_columns = {
        "InvoiceNo_cancel": "Cancellation Invoice",
        "InvoiceDate_cancel": "Cancellation Date",
        "InvoiceNo_standard": "Candidate Source Invoice",
        "InvoiceDate_standard": "Source Date",
        "CustomerID": "Customer ID",
        "StockCode": "Stock Code",
        "Description": "Description",
        "CancelledQuantity": "Cancelled Quantity",
        "OriginalQuantity": "Candidate Source Quantity",
        "CancellationLineRevenue": "Cancellation Value",
        "QuantityCoverageRatio": "Quantity Coverage Ratio",
        "HoursToCancellation": "Hours to Cancellation"
    }


available_columns = [
    column
    for column in display_columns
    if column in selected_data.columns
]

selected_data = (
    selected_data[
        available_columns
    ]
    .rename(
        columns=display_columns
    )
)

st.subheader("Filter Matches")

filter1, filter2 = st.columns(2)


max_hours_available = float(
    selected_data[
        "Hours to Cancellation"
    ].max()
)

max_hours = filter1.number_input(
    "Maximum hours to cancellation",
    min_value=0.0,
    max_value=max_hours_available,
    value=min(
        720.0,
        max_hours_available
    ),
    step=24.0
)


cancellation_values = (
    pd.to_numeric(
        selected_data[
            "Cancellation Value"
        ],
        errors="coerce"
    )
    .abs()
)

max_value_available = float(
    cancellation_values.max()
)

min_value = filter2.number_input(
    "Minimum absolute cancellation value (£)",
    min_value=0.0,
    max_value=max_value_available,
    value=0.0,
    step=10.0
)


selected_data = selected_data[
    (
        selected_data[
            "Hours to Cancellation"
        ] <= max_hours
    )
    & (
        cancellation_values >= min_value
    )
].copy()

st.subheader(selected_label)

st.write(
    f"Rows available: **{len(selected_data):,}**"
)


st.dataframe(
    selected_data,
    width="stretch",
    hide_index=True,
    column_config={
        "Cancellation Value": st.column_config.NumberColumn(
            format="£%.2f"
        ),
        "Quantity Coverage Ratio": st.column_config.NumberColumn(
            format="%.2f"
        ),
        "Hours to Cancellation": st.column_config.NumberColumn(
            format="%.1f"
        )
    }
)
