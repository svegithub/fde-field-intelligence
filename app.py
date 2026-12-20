
import streamlit as st
import pandas as pd
import plotly.express as px
import sqlite3
from pathlib import Path

from src.data_loader import load_datasets, prepare_datasets


# =====================================================
# 1. APPLICATION CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="Field Intelligence",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "database" / "visits.db"


# =====================================================
# 2. LOAD DATASETS
# =====================================================

@st.cache_data
def get_data():
    raw_data = load_datasets()
    return prepare_datasets(raw_data)


try:
    data = get_data()

    bdms = data["bdms"]
    outlets = data["outlets"]
    billing = data["billing"]
    visits = data["visits"]

except Exception as error:
    st.error(f"Unable to load datasets: {error}")
    st.stop()


# =====================================================
# 3. DATABASE MANAGEMENT
# =====================================================

def initialize_database():

    DB_PATH.parent.mkdir(parents=True, exist_ok=True)

    with sqlite3.connect(DB_PATH) as conn:

        conn.execute("""
            CREATE TABLE IF NOT EXISTS new_visits (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                outlet_code TEXT NOT NULL,
                bdm_code TEXT NOT NULL,
                visit_date TEXT NOT NULL,
                purpose TEXT,
                checklist TEXT,
                remarks TEXT,
                next_action TEXT
            )
        """)


def save_visit(
    outlet_code,
    bdm_code,
    visit_date,
    purpose,
    checklist,
    remarks,
    next_action
):

    with sqlite3.connect(DB_PATH) as conn:

        conn.execute("""
            INSERT INTO new_visits (
                outlet_code,
                bdm_code,
                visit_date,
                purpose,
                checklist,
                remarks,
                next_action
            )
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (
            outlet_code,
            bdm_code,
            str(visit_date),
            purpose,
            checklist,
            remarks,
            next_action
        ))


def get_new_visits():

    with sqlite3.connect(DB_PATH) as conn:

        return pd.read_sql_query(
            "SELECT * FROM new_visits ORDER BY id DESC",
            conn
        )


initialize_database()


# =====================================================
# 4. PROFESSIONAL LIGHT THEME
# =====================================================

st.markdown("""
<style>

/* Main application */

.stApp {
    background-color: #FFFFFF;
    color: #172B4D;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
    max-width: 1500px;
}

/* Main headings */

h1, h2, h3 {
    color: #172B4D !important;
}

p, label {
    color: #475569;
}

/* Sidebar */

section[data-testid="stSidebar"] {
    background-color: #F5F7FA;
    border-right: 1px solid #E5E7EB;
}

section[data-testid="stSidebar"] h1,
section[data-testid="stSidebar"] h2 {
    color: #172B4D !important;
}

/* Metric cards */

div[data-testid="stMetric"] {
    background-color: #F5F7FA !important;
    border: 1px solid #E2E8F0;
    border-radius: 12px;
    padding: 18px 20px;
    box-shadow: 0 2px 5px rgba(15, 23, 42, 0.03);
}

div[data-testid="stMetric"] label,
div[data-testid="stMetric"] label p {
    color: #64748B !important;
}

div[data-testid="stMetricValue"],
div[data-testid="stMetricValue"] * {
    color: #172B4D !important;
    font-weight: 700 !important;
}

div[data-testid="stMetricDelta"] {
    color: #475569 !important;
}

/* Dividers */

hr {
    border-color: #E2E8F0;
}

/* Buttons */

.stButton > button,
.stFormSubmitButton > button,
div[data-testid="stFormSubmitButton"] button {
    background-color: #2563EB !important;
    color: #FFFFFF !important;
    border: none !important;
    border-radius: 8px;
    font-weight: 600;
    padding: 10px 18px;
    transition: background-color 0.2s ease;
}

/* Keep form submit button text white */

div[data-testid="stFormSubmitButton"] button p,
div[data-testid="stFormSubmitButton"] button span,
div[data-testid="stFormSubmitButton"] button * {
    color: #FFFFFF !important;
}

/* Hover effect */

.stButton > button:hover,
.stFormSubmitButton > button:hover,
div[data-testid="stFormSubmitButton"] button:hover {
    background-color: #1D4ED8 !important;
    color: #FFFFFF !important;
    border: none !important;
}

/* Inputs */

div[data-baseweb="select"] > div,
div[data-baseweb="input"] > div {
    border-radius: 8px;
}

/* Dataframes */

div[data-testid="stDataFrame"] {
    border: 1px solid #E2E8F0;
    border-radius: 8px;
}

/* Captions */

.stCaption {
    color: #64748B !important;
}

</style>
""", unsafe_allow_html=True)


# =====================================================
# 5. HELPER FUNCTIONS
# =====================================================

def format_outlet_name(row):

    name = row.get("Outlet Name")

    if pd.isna(name) or not str(name).strip():
        return "Unnamed Outlet"

    return str(name)


def get_outlet_label(code):

    match = outlets[outlets["Outlet Code"] == code]

    if match.empty:
        return str(code)

    name = format_outlet_name(match.iloc[0])

    return f"{code} - {name}"


def apply_chart_theme(fig):

    fig.update_layout(
        template="plotly_white",
        paper_bgcolor="#FFFFFF",
        plot_bgcolor="#FFFFFF",
        font=dict(
            family="Arial",
            color="#172B4D",
            size=12
        ),
        title_font=dict(
            color="#172B4D",
            size=16
        ),
        margin=dict(
            l=20,
            r=20,
            t=55,
            b=20
        ),
        hoverlabel=dict(
            bgcolor="#FFFFFF",
            font_color="#172B4D"
        )
    )

    fig.update_xaxes(
        showgrid=False,
        color="#64748B"
    )

    fig.update_yaxes(
        gridcolor="#E2E8F0",
        color="#64748B"
    )

    return fig


# =====================================================
# 6. SIDEBAR NAVIGATION
# =====================================================

st.sidebar.title("FIELD INTELLIGENCE")

st.sidebar.caption(
    "Sales & Outlet Management Platform"
)

st.sidebar.divider()

page = st.sidebar.radio(
    "NAVIGATION",
    [
        "Business Overview",
        "Outlet Explorer",
        "Outlet Intelligence",
        "Visit Management"
    ]
)

st.sidebar.divider()

st.sidebar.markdown(
    "**Tamil Nadu**  \n"
    "Apple iPhone Distribution"
)

st.sidebar.caption(
    "Internal Field Operations Platform"
)


# =====================================================
# 7. BUSINESS OVERVIEW
# =====================================================

if page == "Business Overview":

    st.title("Business Overview")

    st.caption(
        "A consolidated view of outlet performance, "
        "billing activity and field operations."
    )

    # Calculate KPIs

    total_outlets = outlets["Outlet Code"].nunique()

    active_outlets = (
        outlets["Status Clean"] == "active"
    ).sum()

    total_bdms = bdms["BDM Code"].nunique()

    total_visits = visits["Visit ID"].nunique()

    total_billing = billing["Value"].sum()

    total_units = billing["Units"].sum()

    # First row of metrics

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Total Outlets",
        f"{total_outlets:,}"
    )

    col2.metric(
        "Active Outlets",
        f"{active_outlets:,}"
    )

    col3.metric(
        "BDMs",
        f"{total_bdms:,}"
    )

    # Second row of metrics

    col4, col5, col6 = st.columns(3)

    col4.metric(
        "Recorded Visits",
        f"{total_visits:,}"
    )

    col5.metric(
        "Total Billing Value",
        f"₹{total_billing:,.0f}"
    )

    col6.metric(
        "Units Billed",
        f"{total_units:,.0f}"
    )

    st.divider()

    # Charts

    left, right = st.columns(2)

    with left:

        st.subheader("Monthly Billing Trend")

        monthly = (
            billing
            .groupby("Month", as_index=False)
            .agg(
                Billing=("Value", "sum")
            )
            .sort_values("Month")
        )

        fig = px.line(
            monthly,
            x="Month",
            y="Billing",
            markers=True,
            title="Monthly billing value",
            labels={
                "Month": "Month",
                "Billing": "Billing Value (₹)"
            }
        )

        fig.update_traces(
            line=dict(width=3),
            marker=dict(size=8)
        )

        fig = apply_chart_theme(fig)

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    with right:

        st.subheader("Outlet Status Distribution")

        status_data = (
            outlets["Status Clean"]
            .value_counts()
            .reset_index()
        )

        status_data.columns = [
            "Status",
            "Count"
        ]

        fig = px.pie(
            status_data,
            names="Status",
            values="Count",
            hole=0.55,
            title="Outlet status"
        )

        fig = apply_chart_theme(fig)

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    # BDM activity

    st.divider()

    st.subheader("BDM Visit Activity")

    activity = (
        visits
        .groupby(
            ["BDM Code", "BDM Name"],
            as_index=False
        )
        .agg(
            Recorded_Visits=("Visit ID", "nunique")
        )
        .sort_values(
            "Recorded_Visits",
            ascending=False
        )
    )

    st.dataframe(
        activity,
        use_container_width=True,
        hide_index=True
    )

    st.caption(
        "Figures are calculated from the supplied historical CSV datasets."
    )


# =====================================================
# 8. OUTLET EXPLORER
# =====================================================

elif page == "Outlet Explorer":

    st.title("Outlet Explorer")

    st.caption(
        "Search, filter and explore the retail outlet network."
    )

    # Search

    search = st.text_input(
        "Search outlet",
        placeholder="Enter outlet name, code or town..."
    )

    col1, col2 = st.columns(2)

    # Town filter

    towns = (
        outlets["Town Clean"]
        .dropna()
        .unique()
        .tolist()
    )

    towns = ["All"] + sorted(towns)

    selected_town = col1.selectbox(
        "Filter by Town",
        towns
    )

    # Type filter

    types = (
        outlets["Type"]
        .dropna()
        .unique()
        .tolist()
    )

    types = ["All"] + sorted(types)

    selected_type = col2.selectbox(
        "Filter by Outlet Type",
        types
    )

    # Filter records

    filtered = outlets.copy()

    if search:

        search_mask = (
            filtered["Outlet Name"]
            .fillna("")
            .astype(str)
            .str.contains(search, case=False, regex=False)

            |

            filtered["Outlet Code"]
            .fillna("")
            .astype(str)
            .str.contains(search, case=False, regex=False)

            |

            filtered["Town Clean"]
            .fillna("")
            .astype(str)
            .str.contains(search, case=False, regex=False)
        )

        filtered = filtered[search_mask]

    if selected_town != "All":

        filtered = filtered[
            filtered["Town Clean"] == selected_town
        ]

    if selected_type != "All":

        filtered = filtered[
            filtered["Type"] == selected_type
        ]

    # Results

    st.divider()

    st.subheader("Outlet Directory")

    st.caption(
        f"Showing {len(filtered):,} matching outlets"
    )

    display_columns = [
        "Outlet Code",
        "Outlet Name",
        "Type",
        "Town Clean",
        "Owner Name",
        "Phone",
        "Status"
    ]

    st.dataframe(
        filtered[display_columns],
        use_container_width=True,
        hide_index=True
    )


# =====================================================
# 9. OUTLET INTELLIGENCE
# =====================================================

elif page == "Outlet Intelligence":

    st.title("Outlet Intelligence")

    st.caption(
        "Understand outlet performance before visiting the counter."
    )

    outlet_options = (
        outlets["Outlet Code"]
        .dropna()
        .unique()
        .tolist()
    )

    selected_code = st.selectbox(
        "Select Outlet",
        outlet_options,
        format_func=get_outlet_label
    )

    # Selected outlet details

    outlet_row = outlets[
        outlets["Outlet Code"] == selected_code
    ].iloc[0]

    outlet_name = format_outlet_name(outlet_row)

    st.divider()

    st.subheader(outlet_name)

    col1, col2 = st.columns(2)

    with col1:

        st.write(
            f"**Outlet Code:** {selected_code}"
        )

        st.write(
            f"**Town:** {outlet_row['Town Clean']}"
        )

        st.write(
            f"**Outlet Type:** {outlet_row['Type']}"
        )

    with col2:

        st.write(
            f"**Owner:** {outlet_row['Owner Name']}"
        )

        st.write(
            f"**Phone:** {outlet_row['Phone']}"
        )

        st.write(
            f"**Status:** {outlet_row['Status']}"
        )

    # Related records

    outlet_billing = billing[
        billing["Outlet Code"] == selected_code
    ].sort_values("Month")

    outlet_visits = visits[
        visits["Outlet Code"] == selected_code
    ].sort_values(
        "Visit Date",
        ascending=False
    )

    st.divider()

    # Outlet KPIs

    st.subheader("Business Performance")

    a, b, c = st.columns(3)

    a.metric(
        "Total Billing",
        f"₹{outlet_billing['Value'].sum():,.0f}"
    )

    b.metric(
        "Total Units",
        f"{outlet_billing['Units'].sum():,.0f}"
    )

    c.metric(
        "Recorded Visits",
        f"{len(outlet_visits):,}"
    )

    # Billing history

    st.divider()

    st.subheader("Monthly Billing History")

    if not outlet_billing.empty:

        fig = px.bar(
            outlet_billing,
            x="Month",
            y="Value",
            title="Outlet monthly billing",
            labels={
                "Month": "Month",
                "Value": "Billing Value (₹)"
            },
            text_auto=True
        )

        fig = apply_chart_theme(fig)

        st.plotly_chart(
            fig,
            use_container_width=True
        )

        st.dataframe(
            outlet_billing[
                ["Month", "Units", "Value"]
            ],
            use_container_width=True,
            hide_index=True
        )

    else:

        st.info(
            "No billing records available for this outlet."
        )

    # Historical visits

    st.divider()

    st.subheader("Historical Visit Records")

    if not outlet_visits.empty:

        visit_columns = [
            "Visit Date",
            "BDM Name",
            "Check In",
            "Duration (mins)",
            "Purpose",
            "Remarks"
        ]

        st.dataframe(
            outlet_visits[visit_columns],
            use_container_width=True,
            hide_index=True
        )

    else:

        st.info(
            "No historical visit records available."
        )


# =====================================================
# 10. VISIT MANAGEMENT
# =====================================================

elif page == "Visit Management":

    st.title("Visit Management")

    st.caption(
        "Document outlet discussions, checklist completion "
        "and agreed follow-up actions."
    )

    st.info(
        "This form records a visit submitted by the BDM. "
        "It does not independently verify physical presence."
    )

    # Outlet selection

    outlet_options = (
        outlets["Outlet Code"]
        .dropna()
        .unique()
        .tolist()
    )

    with st.form("visit_form"):

        st.subheader("Visit Information")

        selected_outlet = st.selectbox(
            "Select Outlet",
            outlet_options,
            format_func=get_outlet_label
        )

        selected_bdm = st.selectbox(
            "Select BDM",
            bdms["BDM Code"].tolist(),
            format_func=lambda x: (
                f"{x} - " +
                str(
                    bdms.loc[
                        bdms["BDM Code"] == x,
                        "Name"
                    ].iloc[0]
                )
            )
        )

        visit_date = st.date_input(
            "Visit Date"
        )

        purpose = st.selectbox(
            "Visit Purpose",
            [
                "Order Collection",
                "Sales Review",
                "Payment Discussion",
                "Follow-up",
                "Relationship Building",
                "Other"
            ]
        )

        # Checklist

        st.divider()

        st.subheader("Outlet Visit Checklist")

        outlet_type = outlets.loc[
            outlets["Outlet Code"] == selected_outlet,
            "Type"
        ].iloc[0]

        st.caption(
            f"Checklist for outlet type: {outlet_type}"
        )

        checklist_by_type = {

            "General Trade": [
                "Reviewed previous billing performance",
                "Discussed sales challenges",
                "Discussed support requirements",
                "Discussed pending payments",
                "Discussed next order"
            ],

            "Mobile Specialist": [
                "Reviewed previous billing performance",
                "Checked product availability",
                "Discussed customer demand",
                "Discussed pending payments",
                "Discussed next order"
            ],

            "Premium Reseller": [
                "Reviewed sales performance",
                "Discussed premium product requirements",
                "Checked display and product availability",
                "Discussed business support",
                "Discussed next order"
            ],

            "Multi-Yard": [
                "Reviewed overall billing performance",
                "Checked stock availability",
                "Discussed branch-level requirements",
                "Discussed pending payments",
                "Agreed on next order"
            ]
        }

        checklist_items = checklist_by_type.get(
            outlet_type,
            [
                "Reviewed previous billing performance",
                "Discussed sales challenges",
                "Discussed support requirements",
                "Discussed pending payments",
                "Discussed next order"
            ]
        )

        completed = []

        for index, item in enumerate(checklist_items):

            if st.checkbox(
                item,
                key=f"visit_check_{index}"
            ):
                completed.append(item)

        # Visit remarks

        st.divider()

        st.subheader("Visit Outcome")

        remarks = st.text_area(
            "Discussion Remarks",
            placeholder="Enter the important points discussed..."
        )

        next_action = st.text_area(
            "Agreed Next Action",
            placeholder="What should happen after this visit?"
        )

        submitted = st.form_submit_button(
            "Save Visit Record",
            use_container_width=True
        )

        if submitted:

            if not remarks.strip():

                st.error(
                    "Please enter visit remarks before saving."
                )

            elif not next_action.strip():

                st.error(
                    "Please enter the agreed next action."
                )

            else:

                save_visit(
                    selected_outlet,
                    selected_bdm,
                    visit_date,
                    purpose,
                    ", ".join(completed),
                    remarks,
                    next_action
                )

                st.success(
                    "Visit record saved successfully!"
                )

                st.rerun()

    # Newly recorded visits

    st.divider()

    st.subheader("Recently Recorded Visits")

    new_records = get_new_visits()

    if not new_records.empty:

        st.dataframe(
            new_records,
            use_container_width=True,
            hide_index=True
        )

    else:

        st.info(
            "No new visits have been recorded yet."
        )


# =====================================================
# 11. FOOTER
# =====================================================

st.divider()

st.caption(
    "Field Intelligence | Tamil Nadu Distribution Operations"
)
