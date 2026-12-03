# ==========================================
# PHONEPE PULSE DASHBOARD
# BASIC VERSION - WITHOUT PYARROW
# ==========================================

import streamlit as st
import sqlite3
import os

# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="PhonePe Pulse Dashboard",
    page_icon="📱",
    layout="wide"
)

# ==========================================
# DATABASE PATH
# ==========================================

DB_PATH = os.path.join(
    "Data_transformation",
    "cleaned_data",
    "phonepe_pulse.db"
)

# ==========================================
# DASHBOARD TITLE
# ==========================================

st.title("PhonePe Pulse Data Visualization")

st.subheader(
    "Interactive Data Analysis of Digital Payments in India"
)

st.divider()

# ==========================================
# DATABASE CONNECTION
# ==========================================

if not os.path.exists(DB_PATH):

    st.error("Database file not found!")

    st.stop()

connection = sqlite3.connect(DB_PATH)

cursor = connection.cursor()

# ==========================================
# DATABASE TABLES
# ==========================================

cursor.execute("""
    SELECT name
    FROM sqlite_master
    WHERE type = 'table'
    ORDER BY name
""")

tables = cursor.fetchall()

# ==========================================
# DATABASE OVERVIEW
# ==========================================

st.subheader("Database Overview")

col1, col2 = st.columns(2)

with col1:

    st.metric(
        "Total Database Tables",
        len(tables)
    )

with col2:

    st.metric(
        "Database Status",
        "Connected"
    )

st.divider()

# ==========================================
# TABLE DETAILS
# ==========================================

st.subheader("Available Database Tables")

total_rows = 0

for table in tables:

    table_name = table[0]

    cursor.execute(
        f'SELECT COUNT(*) FROM "{table_name}"'
    )

    row_count = cursor.fetchone()[0]

    total_rows += row_count

    st.write(
        f"Database Table: {table_name}"
    )

    st.write(
        f"Total Records: {row_count:,}"
    )

    st.divider()

# ==========================================
# TOTAL RECORDS
# ==========================================

st.subheader("Overall Database Summary")

st.metric(
    "Total Records",
    f"{total_rows:,}"
)

# ==========================================
# FOOTER
# ==========================================

st.caption(
    "PhonePe Pulse Project | Python | SQLite | Streamlit"
)

# ==========================================
# CLOSE CONNECTION
# ==========================================
connection.close()












# ==========================================================
# PHONEPE PULSE - INDIA DIGITAL PAYMENTS ANALYTICS DASHBOARD
# ==========================================================

import streamlit as st
import sqlite3
import pandas as pd
import os

# ==========================================================
# 1. PAGE CONFIGURATION
# ==========================================================

st.set_page_config(
    page_title="PhonePe Pulse Dashboard",
    page_icon="📱",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================================
# 2. DARK PURPLE PHONEPE THEME
# ==========================================================

st.markdown("""
<style>

    /* Main background */
    .stApp {
        background-color: #16002E;
        color: #FFFFFF;
    }

    /* Main headings */
    h1, h2, h3 {
        color: #FFFFFF !important;
    }

    /* Normal text */
    p, label {
        color: #F3E8FF !important;
    }

    /* KPI cards */
    div[data-testid="stMetric"] {
        background-color: #5A189A;
        padding: 20px;
        border-radius: 15px;
        border: 1px solid #C77DFF;
        box-shadow: 0 4px 12px rgba(0,0,0,0.3);
    }

    div[data-testid="stMetricLabel"] {
        color: #FFFFFF !important;
    }

    div[data-testid="stMetricValue"] {
        color: #FFFFFF !important;
    }

    /* Sidebar */
    section[data-testid="stSidebar"] {
        background-color: #240046;
    }

    /* Dividers */
    hr {
        border-color: #7B2CBF;
    }

</style>
""", unsafe_allow_html=True)

# ==========================================================
# 3. DATABASE PATH
# ==========================================================

DB_PATH = os.path.join(
    "Data_transformation",
    "cleaned_data",
    "phonepe_pulse.db"
)

# ==========================================================
# 4. DATABASE CONNECTION
# ==========================================================

if not os.path.exists(DB_PATH):

    st.error("Database file not found!")

    st.write("Expected database location:", DB_PATH)

    st.stop()

try:

    connection = sqlite3.connect(DB_PATH)

    # Check database tables
    tables_df = pd.read_sql_query(
        """
        SELECT name
        FROM sqlite_master
        WHERE type = 'table'
        ORDER BY name
        """,
        connection
    )

except Exception as error:

    st.error("Database connection failed.")

    st.exception(error)

    st.stop()

# ==========================================================
# 5. DASHBOARD HEADER
# ==========================================================

st.title("📱 PhonePe Pulse")

st.subheader(
    "India Digital Payments Analytics Dashboard"
)

st.write(
    "Explore digital transactions, registered users "
    "and merchants across Indian states."
)

st.divider()

# ==========================================================
# 6. DATABASE OVERVIEW
# ==========================================================

st.subheader("Database Overview")

col1, col2 = st.columns(2)

with col1:

    st.metric(
        "Total Database Tables",
        len(tables_df)
    )

with col2:

    st.metric(
        "Database Status",
        "Connected"
    )

# ==========================================================
# 7. LOAD FILTER OPTIONS
# ==========================================================

try:

    years = pd.read_sql_query(
        """
        SELECT DISTINCT year
        FROM map_transaction
        ORDER BY year
        """,
        connection
    )["year"].tolist()

    states = pd.read_sql_query(
        """
        SELECT DISTINCT state
        FROM map_transaction
        ORDER BY state
        """,
        connection
    )["state"].tolist()

    if not years or not states:

        st.error("No years or states found in map_transaction.")

        st.stop()

except Exception as error:

    st.error("Unable to load dashboard filters.")

    st.exception(error)

    st.stop()

# ==========================================================
# 8. DASHBOARD FILTERS
# ==========================================================

st.subheader("Dashboard Filters")

filter1, filter2, filter3 = st.columns(3)

with filter1:

    selected_year = st.selectbox(
        "Select Year",
        years,
        index=len(years) - 1
    )

with filter2:

    quarters = pd.read_sql_query(
        """
        SELECT DISTINCT quarter
        FROM map_transaction
        WHERE year = ?
        ORDER BY quarter
        """,
        connection,
        params=(selected_year,)
    )["quarter"].tolist()

    selected_quarter = st.selectbox(
        "Select Quarter",
        ["All Quarters"] + quarters
    )

with filter3:

    selected_state = st.selectbox(
        "Select State",
        ["All States"] + states
    )

st.divider()

# ==========================================================
# 9. BUILD FILTER CONDITIONS
# ==========================================================

conditions = ["year = ?"]

parameters = [selected_year]

if selected_quarter != "All Quarters":

    conditions.append("quarter = ?")

    parameters.append(selected_quarter)

if selected_state != "All States":

    conditions.append("state = ?")

    parameters.append(selected_state)

where_clause = " AND ".join(conditions)

# ==========================================================
# 10. FETCH TRANSACTION DATA
# ==========================================================

try:

    transaction_query = f"""
    SELECT
        SUM(transaction_count) AS total_transactions,
        SUM(transaction_amount) AS total_amount
    FROM map_transaction
    WHERE {where_clause}
    """

    transaction_data = pd.read_sql_query(
        transaction_query,
        connection,
        params=parameters
    )

    total_transactions = transaction_data.iloc[0][
        "total_transactions"
    ]

    total_amount = transaction_data.iloc[0][
        "total_amount"
    ]

except Exception as error:

    st.error("Transaction data could not be loaded.")

    st.exception(error)

    st.stop()

# ==========================================================
# 11. FETCH REGISTERED USER DATA
# ==========================================================

try:

    user_query = f"""
    SELECT
        SUM(registered_user_count) AS total_users
    FROM map_user
    WHERE {where_clause}
    """

    user_data = pd.read_sql_query(
        user_query,
        connection,
        params=parameters
    )

    total_users = user_data.iloc[0]["total_users"]

except Exception as error:

    st.error("User data could not be loaded.")

    st.exception(error)

    st.stop()

# ==========================================================
# 12. FETCH MERCHANT DATA
# ==========================================================

try:

    merchant_query = f"""
    SELECT
        SUM(registered_merchant_count) AS total_merchants
    FROM map_merchant
    WHERE {where_clause}
    """

    merchant_data = pd.read_sql_query(
        merchant_query,
        connection,
        params=parameters
    )

    total_merchants = merchant_data.iloc[0][
        "total_merchants"
    ]

except Exception as error:

    st.error("Merchant data could not be loaded.")

    st.exception(error)

    st.stop()

# ==========================================================
# 13. HANDLE EMPTY VALUES
# ==========================================================

total_transactions = int(total_transactions or 0)

total_amount = float(total_amount or 0)

total_users = int(total_users or 0)

total_merchants = int(total_merchants or 0)

# ==========================================================
# 14. DISPLAY KPI CARDS
# ==========================================================

st.subheader("PhonePe Business Overview")

col1, col2, col3, col4 = st.columns(4)

with col1:

    st.metric(
        label="Total Transactions",
        value=f"{total_transactions:,}"
    )

with col2:

    st.metric(
        label="Transaction Amount",
        value=f"₹{total_amount / 1_000_000_000:,.2f} B"
    )

with col3:

    st.metric(
        label="Registered Users",
        value=f"{total_users:,}"
    )

with col4:

    st.metric(
        label="Registered Merchants",
        value=f"{total_merchants:,}"
    )

# ==========================================================
# 15. DATABASE TABLE DETAILS
# ==========================================================

st.divider()

with st.expander("View Database Tables and Record Counts"):

    for table in tables_df["name"]:

        cursor = connection.cursor()

        cursor.execute(
            f'SELECT COUNT(*) FROM "{table}"'
        )

        row_count = cursor.fetchone()[0]

        st.write(
            f"**{table}** — {row_count:,} records"
        )

# ==========================================================
# 16. DASHBOARD STATUS
# ==========================================================

st.divider()

st.success(
    "PhonePe Pulse database connected successfully!"
)

st.caption(
    "PhonePe Pulse Analytics | Python | Pandas | "
    "SQLite | Streamlit"
)

# ==========================================================
# 17. CLOSE DATABASE
# ==========================================================
connection.close()










# ==========================================================
# PHONEPE PULSE DATA VISUALIZATION DASHBOARD
# ==========================================================

import streamlit as st
import pandas as pd
import sqlite3
import plotly.express as px
from pathlib import Path

# ==========================================================
# 1. PAGE CONFIGURATION
# ==========================================================

st.set_page_config(
    page_title="PhonePe Pulse Dashboard",
    page_icon="📱",
    layout="wide"
)

# ==========================================================
# 2. DARK PURPLE THEME
# ==========================================================

st.markdown("""
<style>
    .stApp {
        background-color: #16002B;
        color: white;
    }

    h1, h2, h3, p, label {
        color: white !important;
    }

    div[data-testid="stMetric"] {
        background-color: #31005A;
        padding: 20px;
        border-radius: 12px;
        border: 1px solid #8A2BE2;
    }

    div[data-testid="stMetricLabel"] {
        color: #D8B4FE !important;
    }

    div[data-testid="stMetricValue"] {
        color: white !important;
    }

    section[data-testid="stSidebar"] {
        background-color: #240044;
    }
</style>
""", unsafe_allow_html=True)

# ==========================================================
# 3. DATABASE CONNECTION
# ==========================================================

BASE_DIR = Path(__file__).resolve().parent

DB_PATH = (
    BASE_DIR
    / "Data_transformation"
    / "cleaned_data"
    / "phonepe_pulse.db"
)

if not DB_PATH.exists():
    st.error(f"Database not found: {DB_PATH}")
    st.stop()

connection = sqlite3.connect(DB_PATH)

# ==========================================================
# 4. SQL QUERY FUNCTION
# ==========================================================

def read_query(query, params=()):
    return pd.read_sql_query(
        query,
        connection,
        params=params
    )

# ==========================================================
# 5. DASHBOARD HEADER
# ==========================================================

st.title("📱 PhonePe Pulse Dashboard")

st.markdown(
    "### Data Visualization and Exploration"
)

st.markdown(
    "Explore PhonePe transactions, users, merchants "
    "and district-level transaction patterns."
)

st.divider()

# ==========================================================
# 6. DATABASE INFORMATION
# ==========================================================

st.subheader("Database Overview")

table_query = """
SELECT name
FROM sqlite_master
WHERE type = 'table'
ORDER BY name
"""

table_data = read_query(table_query)

total_tables = len(table_data)

row_count_query = """
SELECT
    (SELECT COUNT(*) FROM map_transaction)
    +
    (SELECT COUNT(*) FROM map_user)
    +
    (SELECT COUNT(*) FROM map_merchant)
    AS total_rows
"""

row_data = read_query(row_count_query)

total_rows = int(row_data.iloc[0]["total_rows"])

info1, info2 = st.columns(2)

info1.metric("Database Tables", total_tables)
info2.metric("Combined Map Records", f"{total_rows:,}")

st.divider()

# ==========================================================
# 7. SIDEBAR FILTERS
# ==========================================================

st.sidebar.title("Dashboard Filters")

year_query = """
SELECT DISTINCT year
FROM map_transaction
ORDER BY year
"""

year_data = read_query(year_query)

available_years = year_data["year"].tolist()

year_options = ["All Years"] + available_years

selected_year = st.sidebar.selectbox(
    "Select Year",
    year_options,
    key="phonepe_year_filter"
)

quarter_options = ["All Quarters", 1, 2, 3, 4]

selected_quarter = st.sidebar.selectbox(
    "Select Quarter",
    quarter_options,
    key="phonepe_quarter_filter"
)

state_query = """
SELECT DISTINCT state
FROM map_transaction
ORDER BY state
"""

state_data = read_query(state_query)

available_states = state_data["state"].dropna().tolist()

state_options = ["All States"] + available_states

selected_state = st.sidebar.selectbox(
    "Select State",
    state_options,
    key="phonepe_state_filter"
)

# ==========================================================
# 8. CREATE FILTER CONDITIONS
# ==========================================================

conditions = []
params = []

if selected_year != "All Years":
    conditions.append("year = ?")
    params.append(selected_year)

if selected_quarter != "All Quarters":
    conditions.append("quarter = ?")
    params.append(selected_quarter)

if selected_state != "All States":
    conditions.append("state = ?")
    params.append(selected_state)

if conditions:
    where_clause = "WHERE " + " AND ".join(conditions)
else:
    where_clause = ""

# Year and quarter filters for tables that do not contain state.
time_conditions = []
time_params = []

if selected_year != "All Years":
    time_conditions.append("year = ?")
    time_params.append(selected_year)

if selected_quarter != "All Quarters":
    time_conditions.append("quarter = ?")
    time_params.append(selected_quarter)

if time_conditions:
    time_where_clause = "WHERE " + " AND ".join(time_conditions)
else:
    time_where_clause = ""

# ==========================================================
# 9. KPI CARDS
# ==========================================================

st.subheader("PhonePe Key Performance Indicators")

kpi_query = f"""
SELECT
    COALESCE(SUM(transaction_count), 0) AS total_transactions,
    COALESCE(SUM(transaction_amount), 0) AS total_amount
FROM map_transaction
{where_clause}
"""

kpi_data = read_query(kpi_query, params)

total_transactions = int(
    kpi_data.iloc[0]["total_transactions"]
)

total_amount = float(
    kpi_data.iloc[0]["total_amount"]
)

user_query = f"""
SELECT
    COALESCE(SUM(registered_user_count), 0)
    AS total_users
FROM map_user
{where_clause}
"""

user_data = read_query(user_query, params)

total_users = int(user_data.iloc[0]["total_users"])

merchant_query = f"""
SELECT
    COALESCE(SUM(registered_merchant_count), 0)
    AS total_merchants
FROM map_merchant
{where_clause}
"""

merchant_data = read_query(merchant_query, params)

total_merchants = int(
    merchant_data.iloc[0]["total_merchants"]
)

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Transactions",
    f"{total_transactions:,}"
)

col2.metric(
    "Transaction Amount",
    f"₹{total_amount:,.0f}"
)

col3.metric(
    "Registered Users",
    f"{total_users:,}"
)

col4.metric(
    "Registered Merchants",
    f"{total_merchants:,}"
)

st.divider()

# ==========================================================
# 10. QUARTERLY TRANSACTION ANALYSIS
# ==========================================================

st.subheader("Quarterly Transaction Analysis")

quarterly_query = f"""
SELECT
    year,
    quarter,
    SUM(transaction_count) AS total_transactions
FROM map_transaction
{where_clause}
GROUP BY year, quarter
ORDER BY year, quarter
"""

quarterly_data = read_query(
    quarterly_query,
    params
)

if not quarterly_data.empty:

    quarterly_data["Period"] = (
        quarterly_data["year"].astype(str)
        + " Q"
        + quarterly_data["quarter"].astype(str)
    )

    fig = px.bar(
        quarterly_data,
        x="Period",
        y="total_transactions",
        title="Quarterly Transaction Count",
        color="total_transactions",
        color_continuous_scale="Purples"
    )

    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="#16002B",
        plot_bgcolor="#16002B"
    )

    st.plotly_chart(fig, width="stretch")

else:
    st.warning("No quarterly transaction data available.")

st.divider()

# ==========================================================
# 11. TRANSACTION CATEGORY ANALYSIS
# ==========================================================

st.subheader("Transaction Category Analysis")

category_query = f"""
SELECT
    transaction_category,
    SUM(transaction_count) AS total_transactions
FROM aggregated_transaction
{time_where_clause}
GROUP BY transaction_category
ORDER BY total_transactions DESC
"""

category_data = read_query(
    category_query,
    time_params
)

if not category_data.empty:

    fig = px.pie(
        category_data,
        names="transaction_category",
        values="total_transactions",
        title="Transactions by Category",
        hole=0.4,
        color_discrete_sequence=px.colors.sequential.Purples
    )

    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="#16002B"
    )

    st.plotly_chart(fig, width="stretch")

else:
    st.warning("No transaction category data available.")

st.divider()

# ==========================================================
# 12. TOP 10 TRANSACTION STATES
# ==========================================================

st.subheader("Top 10 Transaction States")

top_state_query = f"""
SELECT
    state,
    SUM(transaction_count) AS total_transactions
FROM top_transaction_states
{where_clause}
GROUP BY state
ORDER BY total_transactions DESC
LIMIT 10
"""

top_state_data = read_query(
    top_state_query,
    params
)

if not top_state_data.empty:

    fig = px.bar(
        top_state_data,
        x="total_transactions",
        y="state",
        orientation="h",
        title="Top 10 States by Transactions",
        color="total_transactions",
        color_continuous_scale="Purples"
    )

    fig.update_layout(
        template="plotly_dark",
        yaxis=dict(autorange="reversed"),
        paper_bgcolor="#16002B",
        plot_bgcolor="#16002B"
    )

    st.plotly_chart(fig, width="stretch")

else:
    st.warning("No state transaction data available.")

st.divider()

# ==========================================================
# 13. TOP 10 TRANSACTION DISTRICTS
# ==========================================================

st.subheader("Top 10 Transaction Districts")

top_district_query = f"""
SELECT
    district,
    SUM(transaction_count) AS total_transactions
FROM top_transaction_districts
{where_clause}
GROUP BY district
ORDER BY total_transactions DESC
LIMIT 10
"""

top_district_data = read_query(
    top_district_query,
    params
)

if not top_district_data.empty:

    fig = px.bar(
        top_district_data,
        x="total_transactions",
        y="district",
        orientation="h",
        title="Top 10 Districts by Transactions",
        color="total_transactions",
        color_continuous_scale="Purples"
    )

    fig.update_layout(
        template="plotly_dark",
        yaxis=dict(autorange="reversed"),
        paper_bgcolor="#16002B",
        plot_bgcolor="#16002B"
    )

    st.plotly_chart(fig, width="stretch")

else:
    st.warning("No district transaction data available.")

st.divider()

# ==========================================================
# 14. REGISTERED USER ANALYSIS
# ==========================================================

st.subheader("Registered User Analysis")

registered_user_query = f"""
SELECT
    year,
    quarter,
    SUM(registered_user_count) AS total_users
FROM map_user
{where_clause}
GROUP BY year, quarter
ORDER BY year, quarter
"""

registered_user_data = read_query(
    registered_user_query,
    params
)

if not registered_user_data.empty:

    registered_user_data["Period"] = (
        registered_user_data["year"].astype(str)
        + " Q"
        + registered_user_data["quarter"].astype(str)
    )

    fig = px.line(
        registered_user_data,
        x="Period",
        y="total_users",
        markers=True,
        title="Quarterly Registered Users",
        color_discrete_sequence=["#C084FC"]
    )

    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="#16002B",
        plot_bgcolor="#16002B"
    )

    st.plotly_chart(fig, width="stretch")

else:
    st.warning("No registered user data available.")

st.divider()

# ==========================================================
# 15. REGISTERED MERCHANT ANALYSIS
# ==========================================================

st.subheader("Registered Merchant Analysis")

registered_merchant_query = f"""
SELECT
    year,
    quarter,
    SUM(registered_merchant_count) AS total_merchants
FROM map_merchant
{where_clause}
GROUP BY year, quarter
ORDER BY year, quarter
"""

registered_merchant_data = read_query(
    registered_merchant_query,
    params
)

if not registered_merchant_data.empty:

    registered_merchant_data["Period"] = (
        registered_merchant_data["year"].astype(str)
        + " Q"
        + registered_merchant_data["quarter"].astype(str)
    )

    fig = px.bar(
        registered_merchant_data,
        x="Period",
        y="total_merchants",
        title="Quarterly Registered Merchants",
        color="total_merchants",
        color_continuous_scale="Purples"
    )

    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="#16002B",
        plot_bgcolor="#16002B"
    )

    st.plotly_chart(fig, width="stretch")

else:
    st.warning("No registered merchant data available.")

st.divider()

# ==========================================================
# 16. INDIA GEOGRAPHICAL TRANSACTION MAP
# ==========================================================

st.subheader("India State-wise Transaction Map")

map_query = f"""
SELECT
    state,
    SUM(transaction_count) AS total_transactions,
    SUM(transaction_amount) AS total_amount
FROM map_transaction
{where_clause}
GROUP BY state
ORDER BY total_transactions DESC
"""

map_data = read_query(
    map_query,
    params
)

# Approximate geographical coordinates of states and UTs.

state_coordinates = {
    "andaman & nicobar islands": (11.7401, 92.6586),
    "andhra pradesh": (15.9129, 79.7400),
    "arunachal pradesh": (28.2180, 94.7278),
    "assam": (26.2006, 92.9376),
    "bihar": (25.0961, 85.3131),
    "chandigarh": (30.7333, 76.7794),
    "chhattisgarh": (21.2787, 81.8661),
    "dadra & nagar haveli & daman & diu": (20.1809, 73.0169),
    "delhi": (28.7041, 77.1025),
    "goa": (15.2993, 74.1240),
    "gujarat": (22.2587, 71.1924),
    "haryana": (29.0588, 76.0856),
    "himachal pradesh": (31.1048, 77.1734),
    "jammu & kashmir": (33.7782, 76.5762),
    "jharkhand": (23.6102, 85.2799),
    "karnataka": (15.3173, 75.7139),
    "kerala": (10.8505, 76.2711),
    "ladakh": (34.1526, 77.5771),
    "lakshadweep": (10.5667, 72.6417),
    "madhya pradesh": (22.9734, 78.6569),
    "maharashtra": (19.7515, 75.7139),
    "manipur": (24.6637, 93.9063),
    "meghalaya": (25.4670, 91.3662),
    "mizoram": (23.1645, 92.9376),
    "nagaland": (26.1584, 94.5624),
    "odisha": (20.9517, 85.0985),
    "puducherry": (11.9416, 79.8083),
    "punjab": (31.1471, 75.3412),
    "rajasthan": (27.0238, 74.2179),
    "sikkim": (27.5330, 88.5122),
    "tamil nadu": (11.1271, 78.6569),
    "telangana": (18.1124, 79.0193),
    "tripura": (23.9408, 91.9882),
    "uttar pradesh": (26.8467, 80.9462),
    "uttarakhand": (30.0668, 79.0193),
    "west bengal": (22.9868, 87.8550)
}

def normalize_state(state):
    return " ".join(
        str(state).lower().replace("-", " ").replace("_", " ").split()
    )

# Add coordinates to the map data.

if not map_data.empty:

    map_data["normalized_state"] = (
        map_data["state"].apply(normalize_state)
    )

    map_data["latitude"] = map_data[
        "normalized_state"
    ].map(
        lambda state: state_coordinates.get(state, (None, None))[0]
    )

    map_data["longitude"] = map_data[
        "normalized_state"
    ].map(
        lambda state: state_coordinates.get(state, (None, None))[1]
    )

    map_data = map_data.dropna(
        subset=["latitude", "longitude"]
    )

if not map_data.empty:

    fig = px.scatter_geo(
        map_data,
        lat="latitude",
        lon="longitude",
        size="total_transactions",
        color="total_transactions",
        hover_name="state",
        hover_data={
            "total_transactions": ":,",
            "total_amount": ":,.2f",
            "latitude": False,
            "longitude": False,
            "normalized_state": False
        },
        title="State-wise PhonePe Transactions",
        color_continuous_scale="Purples",
        size_max=35
    )

    fig.update_geos(
        center=dict(lat=22.5, lon=79.0),
        projection_scale=4,
        lataxis_range=[5, 38],
        lonaxis_range=[65, 100],
        showcountries=True,
        countrycolor="white",
        showland=True,
        landcolor="#2B1740",
        showocean=True,
        oceancolor="#16002B"
    )

    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="#16002B",
        geo_bgcolor="#16002B",
        height=600
    )

    st.plotly_chart(fig, width="stretch")

else:
    st.warning(
        "No geographical data available for the selected filters."
    )

st.divider()

# ==========================================================
# 17. FOOTER
# ==========================================================

st.markdown("""
<center>
    <h4>PhonePe Pulse Data Visualization Project</h4>
    <p>Developed using Python, Pandas, SQLite, Plotly and Streamlit</p>
</center>
""", unsafe_allow_html=True)

# ==========================================================
# 18. CLOSE DATABASE CONNECTION
# ==========================================================

connection.close()
