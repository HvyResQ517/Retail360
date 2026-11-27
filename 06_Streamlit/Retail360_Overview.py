from pathlib import Path

import pandas as pd
import streamlit as st

st.set_page_config(
    page_title="Retail360 Analytics Explorer",
    page_icon="📊",
    layout="wide"
)

BASE_DIR = Path(__file__).resolve().parent

CANCELLATION_FILE = (
    BASE_DIR
    / "data"
    / "Retail360_Cancellation_Matching_Results.xlsx"
)

CUSTOMER_FILE = (
    BASE_DIR
    / "data"
    / "Retail360_Customer_Cancellation_Profile.xlsx"
)


@st.cache_data
def load_cancellation_summary():
    return pd.read_excel(
        CANCELLATION_FILE,
        sheet_name="Summary",
        engine="openpyxl"
    )


@st.cache_data
def load_customer_segments():
    return pd.read_excel(
        CUSTOMER_FILE,
        sheet_name="Segment_Summary",
        engine="openpyxl"
    )


cancellation_summary = load_cancellation_summary()
customer_segments = load_customer_segments()

st.title("Retail360 Analytics Explorer")

st.subheader(
    "End-to-End Retail Analytics Portfolio Project"
)

st.write(
    """
    Retail360 follows one validated retail transaction dataset
    through multiple analytical tools, using each platform where
    it adds distinct value.
    """
)

st.subheader("Executive Overview")

kpi1, kpi2, kpi3, kpi4 = st.columns(4)

with kpi1:
    st.metric(
        label="Transaction Lines",
        value="541,909"
    )

with kpi2:
    st.metric(
        label="Countries",
        value="38"
    )

with kpi3:
    st.metric(
        label="Cancellation Lines",
        value="9,288"
    )

with kpi4:
    st.metric(
        label="Identifiable Customers",
        value="4,372"
    )

st.divider()

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown("### Excel")
    st.write("Data preparation and foundational business analysis")

with col2:
    st.markdown("### Orange")
    st.write("Exploratory and statistical analysis")

with col3:
    st.markdown("### Tableau")
    st.write("Executive visualization and business communication")

with col4:
    st.markdown("### Python")
    st.write("Reproducible analytical extensions")

st.divider()

st.header("About This Application")

st.write(
    """
    The Retail360 Analytics Explorer extends the completed
    Excel, Orange, Tableau, and Python analysis into an
    interactive application.

    The application will provide access to executive-level
    findings, cancellation matching results, and customer
    cancellation profiles without requiring the full
    transaction-level dataset.
    """
)

st.info(
    "Retail360 analysis is based on the complete 541,909-row "
    "cleaned analytical dataset."
)

st.divider()

st.header("Cancellation Matching")

combined_match = cancellation_summary.loc[
    cancellation_summary["MatchType"]
    == "Combined within 30 days"
].iloc[0]

match1, match2, match3 = st.columns(3)

with match1:
    st.metric(
        label="Candidate-Matched Lines",
        value=f"{int(combined_match['MatchedRows']):,}"
    )

with match2:
    st.metric(
        label="Matched Cancellation Value",
        value=(
            f"£{combined_match['AbsoluteCancellationValue']:,.0f}"
        )
    )

with match3:
    st.metric(
        label="Matchable Value Coverage",
        value=(
            f"{combined_match['PercentOfMatchableValue']:.1f}%"
        )
    )

st.caption(
    "Higher-confidence candidates use a 30-day window. "
    "These are rule-based candidate relationships, not "
    "confirmed invoice lineage."
)

st.divider()

st.header("Customer Cancellation Profile")

high_all_three = customer_segments.loc[
    customer_segments[
        "CancellationRiskSegment"
    ] == "High on all 3 dimensions"
].iloc[0]

cust1, cust2, cust3 = st.columns(3)

with cust1:
    st.metric(
        label="Eligible Customers",
        value="1,338"
    )

with cust2:
    st.metric(
        label="High on All 3 Dimensions",
        value=f"{int(high_all_three['Customers']):,}"
    )

with cust3:
    st.metric(
        label="Share of Eligible Customers",
        value=(
            f"{high_all_three['PercentOfEligibleCustomers']:.2f}%"
        )
    )

st.caption(
    "Segmentation evaluates cancellation-line rate, "
    "cancellation-value rate, and absolute cancellation value "
    "using cohort-based 90th-percentile thresholds."
)