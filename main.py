import streamlit as st

st.title("📊 DCA Break-even Calculator")

col1, col2 = st.columns(2)
with col1:
    initial_capital = st.number_input("Initial Investment ($)", min_value=0, value=150000, step=1000)
    buy_price = st.number_input("Average Buy Price ($)", min_value=0.01, value=7.92, step=0.01)
with col2:
    current_price = st.number_input("Current Market Price ($)", min_value=0.01, value=6.86, step=0.01)
    dca_amount = st.number_input("Additional Investment ($)", min_value=0, value=50000, step=1000)

st.markdown(
    """
    <a href="https://endowus.com/investment-funds-list/allianz-income-and-growth-fund-sgd-hedged-dist-LU0943347566"
       target="_blank">
        <button style="padding:10px 16px; border-radius:8px; border:none; cursor:pointer;">
            View on Endowus - Allianz Income and Growth Fund SGD-Hedged (Dist.)
        </button>
    </a>
    """,
    unsafe_allow_html=True
)

if buy_price > 0 and current_price > 0:
    # Original Position Calculations
    original_units = initial_capital / buy_price
    current_value = original_units * current_price
    unrealized_pl = current_value - initial_capital

    # 1. Recovery Stats
    st.divider()
    st.subheader("1. Position Overview")

    required_gain = ((buy_price - current_price) / current_price) * 100

    col_a, col_b = st.columns(2)
    col_a.metric("Unrealized P/L", f"${unrealized_pl:,.2f}", f"{((current_price / buy_price) - 1) * 100:.2f}%")
    col_b.metric("Required Gain to Break Even", f"{required_gain:.2f}%")

    # 2. DCA Calculation
    st.divider()
    st.subheader("2. DCA Results")

    # Math for the new position
    new_units_bought = dca_amount / current_price
    total_units = original_units + new_units_bought
    total_investment = initial_capital + dca_amount
    new_avg_price = total_investment / total_units

    # New recovery stats
    new_required_gain = ((new_avg_price - current_price) / current_price) * 100

    st.write(f"By investing an additional **${dca_amount:,.2f}**:")

    c1, c2, c3 = st.columns(3)
    c1.info(f"**New Avg Price**\n\n${new_avg_price:.4f}")
    c2.success(f"**New Break-even**\n\n+{new_required_gain:.2f}% pump")
    c3.warning(f"**Total Units**\n\n{total_units:,.2f}")

    if new_avg_price < buy_price:
        reduction = ((buy_price - new_avg_price) / buy_price) * 100
        st.write(f"💡 This reduces your break-even price by **{reduction:.2f}%**.")

else:
    st.error("Please enter valid prices.")