"""
Zenith Capital Treasury Dashboard
-----------------------------------
A non-custodial BNB Infrastructure Staking portfolio tracker,
built as an executive corporate dashboard.

Run with:
    streamlit run zenith_capital_treasury.py
"""

import streamlit as st
import pandas as pd

# --------------------------------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------------------------------
st.set_page_config(
    page_title="Zenith Capital Treasury",
    page_icon="🏛️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# --------------------------------------------------------------------------
# DARK MODE / CUSTOM STYLING
# --------------------------------------------------------------------------
st.markdown(
    """
    <style>
        .stApp {
            background-color: #0E1117;
            color: #E6E6E6;
        }
        section[data-testid="stSidebar"] {
            background-color: #12151C;
            border-right: 1px solid #262730;
        }
        div[data-testid="stMetric"] {
            background-color: #161A23;
            border: 1px solid #2A2E3A;
            border-radius: 12px;
            padding: 18px 20px 12px 20px;
        }
        div[data-testid="stMetricLabel"] {
            color: #9AA4B2;
            font-weight: 600;
        }
        div[data-testid="stMetricValue"] {
            color: #F5C542;
        }
        h1, h2, h3 {
            color: #F5F5F5;
        }
        .zenith-subtitle {
            color: #9AA4B2;
            font-size: 16px;
            margin-top: -10px;
            margin-bottom: 25px;
        }
        .risk-box {
            background-color: #161A23;
            border: 1px solid #2A2E3A;
            border-left: 5px solid #F5C542;
            border-radius: 10px;
            padding: 22px 26px;
            margin-top: 10px;
        }
        .risk-box h4 {
            color: #F5C542;
            margin-bottom: 6px;
        }
        .risk-box p {
            color: #C7CDD6;
            font-size: 15px;
            line-height: 1.55;
        }
        thead tr th {
            background-color: #1A1E28 !important;
            color: #F5C542 !important;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

# --------------------------------------------------------------------------
# HELPER FORMATTERS
# --------------------------------------------------------------------------
def fmt_usd(value: float) -> str:
    return f"${value:,.2f}"

def fmt_bnb(value: float) -> str:
    return f"{value:,.4f} BNB"

# --------------------------------------------------------------------------
# SIMPLE PASSWORD GATE (INTERNAL USE ONLY)
# --------------------------------------------------------------------------
APP_PASSWORD = "zenith2026"  # <-- change this to your own password before deploying

def check_password() -> bool:
    def password_entered():
        if st.session_state.get("password_input") == APP_PASSWORD:
            st.session_state["password_correct"] = True
            del st.session_state["password_input"]
        else:
            st.session_state["password_correct"] = False

    if st.session_state.get("password_correct", False):
        return True

    st.markdown("## 🏛️ Zenith Capital Treasury")
    st.text_input(
        "Enter Access Password",
        type="password",
        key="password_input",
        on_change=password_entered,
    )
    if "password_correct" in st.session_state and not st.session_state["password_correct"]:
        st.error("Incorrect password.")
    return False

if not check_password():
    st.stop()

# --------------------------------------------------------------------------
# SIDEBAR — FUND CONFIGURATIONS
# --------------------------------------------------------------------------
st.sidebar.title("Fund Configurations")

total_bnb_staked = st.sidebar.number_input(
    "Total BNB Staked",
    min_value=1.0,
    max_value=50000.0,
    value=1000.0,
    step=1.0,
    help="The total quantity of BNB currently committed to infrastructure staking.",
)

live_bnb_price = st.sidebar.number_input(
    "Live BNB Price (USD)",
    min_value=0.01,
    value=553.44,
    step=0.01,
    format="%.2f",
    help="Current market price of BNB in USD.",
)

network_apr = st.sidebar.slider(
    "Network APR %",
    min_value=1.0,
    max_value=10.0,
    value=5.2,
    step=0.1,
    help="Annual Percentage Rate offered by the infrastructure staking validators.",
)

st.sidebar.markdown("---")
st.sidebar.caption("Zenith Capital Treasury · Internal Use Only")

# --------------------------------------------------------------------------
# CORE CALCULATIONS (SIMPLE, NON-COMPOUNDING)
# --------------------------------------------------------------------------
apr_decimal = network_apr / 100.0

yearly_bnb_earned = total_bnb_staked * apr_decimal
monthly_bnb_earned = yearly_bnb_earned / 12.0
daily_bnb_earned = yearly_bnb_earned / 365.0

total_value_usd = total_bnb_staked * live_bnb_price
monthly_value_usd = monthly_bnb_earned * live_bnb_price
daily_value_usd = daily_bnb_earned * live_bnb_price
yearly_value_usd = yearly_bnb_earned * live_bnb_price

# --------------------------------------------------------------------------
# MAIN HEADER
# --------------------------------------------------------------------------
st.markdown("# 🏛️ Zenith Capital Treasury Dashboard")
st.markdown(
    '<p class="zenith-subtitle">Non-Custodial Infrastructure Asset Management Ledger</p>',
    unsafe_allow_html=True,
)

# --------------------------------------------------------------------------
# TOP-LINE METRICS
# --------------------------------------------------------------------------
col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        label="💎 Total Assets Staked",
        value=fmt_bnb(total_bnb_staked),
        delta=fmt_usd(total_value_usd),
        delta_color="off",
    )

with col2:
    st.metric(
        label="📆 Monthly Passive Revenue",
        value=fmt_bnb(monthly_bnb_earned),
        delta=fmt_usd(monthly_value_usd),
        delta_color="off",
    )

with col3:
    st.metric(
        label="☀️ Daily Rental Payout",
        value=fmt_bnb(daily_bnb_earned),
        delta=fmt_usd(daily_value_usd),
        delta_color="off",
    )

st.markdown("---")

# --------------------------------------------------------------------------
# CASH FLOW PROJECTIONS (NO COMPOUNDING)
# --------------------------------------------------------------------------
st.header("📊 Automated Cash Flow Projections (No Compounding)")
st.caption("Simple linear yield projections based on the current Network APR — rewards are not reinvested.")

cash_flow_df = pd.DataFrame(
    {
        "Period": ["Daily", "Monthly", "Yearly"],
        "BNB Earned": [
            fmt_bnb(daily_bnb_earned),
            fmt_bnb(monthly_bnb_earned),
            fmt_bnb(yearly_bnb_earned),
        ],
        "USD Cash Value": [
            fmt_usd(daily_value_usd),
            fmt_usd(monthly_value_usd),
            fmt_usd(yearly_value_usd),
        ],
    }
)

st.dataframe(cash_flow_df, use_container_width=True, hide_index=True)

st.markdown("---")

# --------------------------------------------------------------------------
# 5-YEAR COMPOUNDING SIMULATION (100% REINVESTED)
# --------------------------------------------------------------------------
st.header("📈 5-Year Sovereign Fund Compounding Simulation (100% Reinvested)")
st.caption("Assumes all staking rewards are reinvested annually into the validator pool at a constant Network APR.")

simulation_rows = []
running_balance = total_bnb_staked

for year in range(1, 6):
    starting_balance = running_balance
    rewards_earned = starting_balance * apr_decimal
    ending_balance = starting_balance + rewards_earned
    final_fund_value_usd = ending_balance * live_bnb_price

    simulation_rows.append(
        {
            "Year": f"Year {year}",
            "Starting Balance": fmt_bnb(starting_balance),
            "Staking Rewards Earned": fmt_bnb(rewards_earned),
            "Ending Balance": fmt_bnb(ending_balance),
            "Final Fund Value (USD)": fmt_usd(final_fund_value_usd),
        }
    )

    running_balance = ending_balance

compounding_df = pd.DataFrame(simulation_rows)
st.dataframe(compounding_df, use_container_width=True, hide_index=True)

total_growth_bnb = running_balance - total_bnb_staked
total_growth_usd = (running_balance * live_bnb_price) - total_value_usd

g1, g2 = st.columns(2)
with g1:
    st.metric("5-Year Net BNB Growth", fmt_bnb(total_growth_bnb))
with g2:
    st.metric("5-Year Net USD Growth", fmt_usd(total_growth_usd))

st.markdown("---")

# --------------------------------------------------------------------------
# RISK MANAGEMENT PROFILE
# --------------------------------------------------------------------------
st.header("🛡️ Risk Management Profile")

st.markdown(
    """
    <div class="risk-box">
        <h4>🔒 Medium-Term 7-Day Unbonding Security Rule</h4>
        <p>
            All staked positions in this treasury are subject to a mandatory <b>7-day unbonding
            (notice) period</b> before funds can be unlocked and withdrawn. This is a deliberate
            structural safeguard — it prevents impulsive, emotionally-driven liquidation during
            short-term market volatility, and gives fund managers a built-in cooling-off window
            to make deliberate, rational capital allocation decisions.
        </p>
        <h4>🧩 Multi-Validator Diversification Strategy</h4>
        <p>
            Large fund balances should never be concentrated with a single validator. Zenith
            Capital policy is to split total staked capital across <b>4 to 5 top-tier,
            institutional-grade validators</b>. This eliminates single-point-of-failure risk —
            protecting the treasury from validator downtime, slashing events, or operator-level
            incidents that could otherwise impact the entire fund at once.
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

st.markdown("---")
st.caption(
    "Zenith Capital Treasury Dashboard · Figures are illustrative projections based on current "
    "inputs and do not constitute financial advice or a guarantee of future returns."
)
