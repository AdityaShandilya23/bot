"""
Bonus lightweight UI for the Binance Futures Testnet Trading Bot.

This file is UI ONLY — all order/API logic lives in orders.py (Exchange class).

Run with:
    pip install -r requirements.txt
    streamlit run app.py
"""

from pathlib import Path

import streamlit as st

from orders import Exchange

# ============================================================
# PAGE CONFIG & STYLING
# ============================================================

st.set_page_config(
    page_title="Binance Futures Testnet Bot",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown("""
<style>
.block-container { padding-top: 2rem; max-width: 1200px; }

div[data-testid="stMetric"] {
    background: linear-gradient(180deg, #1a1d24 0%, #14161b 100%);
    border: 1px solid #2a2d35;
    border-radius: 12px;
    padding: 14px 16px;
}
div[data-testid="stMetricValue"] { font-size: 1.4rem; }

.stButton > button {
    border-radius: 8px;
    font-weight: 600;
    border: none;
    transition: all 0.15s ease;
}
.stButton > button:hover:not(:disabled) {
    transform: translateY(-1px);
    box-shadow: 0 6px 16px rgba(255, 75, 75, 0.18);
}

.status-pill {
    display: inline-flex;
    align-items: center;
    gap: 8px;
    font-weight: 600;
    font-size: 0.95rem;
    padding: 6px 14px;
    border-radius: 999px;
}
.status-connected { background: rgba(0, 204, 150, 0.12); color: #00CC96; }
.status-disconnected { background: rgba(239, 85, 59, 0.12); color: #EF553B; }

.section-card {
    background: #14161b;
    border: 1px solid #23262e;
    border-radius: 14px;
    padding: 20px 22px;
    margin-bottom: 16px;
}

h1, h2, h3 { letter-spacing: -0.01em; }
</style>
""", unsafe_allow_html=True)


# ============================================================
# SESSION STATE
# ============================================================

for key, default in [("exchange", None), ("response", None)]:
    if key not in st.session_state:
        st.session_state[key] = default


# ============================================================
# SIDEBAR — CONNECTION
# ============================================================

with st.sidebar:
    st.title("🔑 API Connection")
    st.caption("Binance **Futures Testnet** only — get keys at testnet.binancefuture.com")

    with st.form("auth_form"):
        api_key_input = st.text_input("API Key", type="password")
        secret_key_input = st.text_input("Secret Key", type="password")
        connect_btn = st.form_submit_button("🔌 Connect", use_container_width=True)

        if connect_btn:
            # Remove ALL whitespace anywhere (not just edges) — pasted keys can
            # pick up a stray space/newline in the middle depending on where
            # they were copied from, which breaks the key silently.
            clean_api = "".join(api_key_input.split()).strip("'\"")
            clean_secret = "".join(secret_key_input.split()).strip("'\"")

            if not clean_api or not clean_secret:
                st.error("Please provide both API and Secret keys.")
            else:
                st.caption(f"Key length: {len(clean_api)} · Secret length: {len(clean_secret)}")
                with st.spinner("Connecting to Binance Testnet..."):
                    try:
                        st.session_state.exchange = Exchange(clean_api, clean_secret)
                        st.success("Connected successfully!")
                    except Exception as e:
                        st.session_state.exchange = None
                        st.error(f"Connection failed: {e}")

    if st.session_state.exchange:
        st.markdown('<div class="status-pill status-connected">🟢 Connected</div>', unsafe_allow_html=True)
    else:
        st.markdown('<div class="status-pill status-disconnected">🔴 Not connected</div>', unsafe_allow_html=True)


# ============================================================
# MAIN LAYOUT
# ============================================================

st.title("🤖 Binance Futures Testnet Bot")
st.caption("Place Market and Limit orders against Binance USDT-M Futures Testnet.")

left_col, right_col = st.columns([7, 5], gap="large")

# --- LEFT: ORDER FORM ---
with left_col:
    st.markdown('<div class="section-card">', unsafe_allow_html=True)
    st.subheader("⚡ Place Order")

    with st.form("order_form"):
        symbol = st.text_input("Trading Symbol", value="BTCUSDT").upper().strip()

        c1, c2 = st.columns(2)
        with c1:
            side = st.selectbox("Side", ["BUY", "SELL"])
        with c2:
            order_type = st.selectbox("Order Type", ["MARKET", "LIMIT"])

        c3, c4 = st.columns(2)
        with c3:
            quantity = st.number_input("Quantity", min_value=0.0, value=0.010, step=0.001, format="%.4f")
        with c4:
            price = st.number_input(
                "Limit Price", min_value=0.0, value=65000.0, step=10.0,
                disabled=(order_type == "MARKET"),
            )

        is_disconnected = st.session_state.exchange is None
        submit_order = st.form_submit_button(
            "🚀 Execute Order", use_container_width=True, disabled=is_disconnected
        )

        if submit_order:
            if quantity <= 0:
                st.error("Quantity must be greater than 0.")
            elif order_type == "LIMIT" and price <= 0:
                st.error("Price must be greater than 0 for LIMIT orders.")
            else:
                with st.spinner("Submitting order to Binance..."):
                    try:
                        final_price = price if order_type == "LIMIT" else None
                        response = st.session_state.exchange.place_order(
                            symbol=symbol, side=side, order_type=order_type,
                            quantity=quantity, price=final_price,
                        )
                        response = st.session_state.exchange.check_status(symbol,response['orderId'])
                        st.session_state.response = response
                        st.toast("Order submitted successfully!", icon="✅")
                    except Exception as e:
                        st.error(f"Order failed: {e}")

    if is_disconnected:
        st.caption("🔒 Connect your API keys in the sidebar to unlock order placement.")
    st.markdown('</div>', unsafe_allow_html=True)

# --- RIGHT: RESPONSE ---
with right_col:
    st.markdown('<div class="section-card">', unsafe_allow_html=True)
    st.subheader("🧾 Last Order")

    if st.session_state.response:
        r = st.session_state.response
        mc1, mc2 = st.columns(2)
        with mc1:
            st.metric("Order ID", r.get("orderId", "N/A"))
            st.metric("Executed Qty", r.get("executedQty", "0"))
        with mc2:
            st.metric("Status", r.get("status", "UNKNOWN"))
            avg_price = float(r.get("avgPrice", 0) or 0)
            limit_price = float(r.get("price", 0) or 0)
            if avg_price > 0:
                st.metric("Average Price", avg_price)
            elif limit_price > 0:
                st.metric("Limit Price", limit_price)

        if st.button("🔄 Refresh Order Status", use_container_width=True):
            with st.spinner("Fetching latest status..."):
                try:
                    updated = st.session_state.exchange.check_status(
                        r.get("symbol", "BTCUSDT"), r["orderId"]
                    )
                    st.session_state.response = updated
                    st.toast(f"Status updated: {updated['status']}", icon="ℹ️")
                except Exception as e:
                    st.error(f"Failed to refresh: {e}")
    else:
        st.info("No order placed yet this session.")
    st.markdown('</div>', unsafe_allow_html=True)


# ============================================================
# LOGS
# ============================================================

st.divider()
st.subheader("📜 System Logs")

tab_order, tab_error = st.tabs(["✅ Order Logs", "⚠️ Error Logs"])


def read_latest_log(log_dir_name):
    log_dir = Path("logs") / log_dir_name
    if log_dir.exists():
        files = sorted(log_dir.glob("*.log"))
        if files:
            return files[-1].read_text()
    return None


with tab_order:
    order_logs = read_latest_log("ORDER")
    st.code(order_logs, language="text") if order_logs else st.info("No order logs generated yet.")

with tab_error:
    error_logs = read_latest_log("ERROR")
    st.code(error_logs, language="text") if error_logs else st.success("No errors logged.")