


import streamlit as st
import pandas as pd
import numpy as np
import time

st.set_page_config(page_title="Pro Dashboard", layout="wide")

st.title("📊 Multiplier Analytics Pro")

# AUTO REFRESH
refresh_rate = st.sidebar.slider("Refresh (seconds)", 1, 10, 3)

# LOAD DATA
@st.cache_data
def load_data():
    try:
        df = pd.read_csv("data.csv")
        return df
    except:
        return pd.DataFrame(columns=["multiplier"])

df = load_data()


if df.empty:
    st.warning("No data found")
    st.stop()

# FILTER RANGE
min_val, max_val = st.sidebar.slider(
    "Filter range", 1.0, 10.0, (1.0, 5.0)
)

filtered = df[
    (df["multiplier"] >= min_val) &
    (df["multiplier"] <= max_val)
]

# METRICS
avg = filtered["multiplier"].mean()
low = (filtered["multiplier"] < 1.3).sum()
high = (filtered["multiplier"] > 2).sum()

col1, col2, col3 = st.columns(3)

col1.metric("Average", round(avg, 2))
col2.metric("Low (<1.3)", low)
col3.metric("High (>2)", high)

# LINE CHART

st.subheader("📈 Trend")
st.line_chart(filtered["multiplier"])

# HISTOGRAM
st.subheader("📊 Distribution")
st.bar_chart(filtered["multiplier"].value_counts())

# 🔥 STREAK DETECTION
st.subheader("🔥 Streaks")

streak = 0
max_streak = 0



import streamlit as st
import pandas as pd
import numpy as np
import time

st.set_page_config(page_title="Pro Dashboard", layout="wide")

st.title("📊 Multiplier Analytics Pro")

# AUTO REFRESH
refresh_rate = st.sidebar.slider("Refresh (seconds)", 1, 10, 3)

# LOAD DATA
@st.cache_data
def load_data():
    try:
        df = pd.read_csv("data.csv")
        return df
    except:
        return pd.DataFrame(columns=["multiplier"])

df = load_data()


if df.empty:
    st.warning("No data found")
    st.stop()

# FILTER RANGE
min_val, max_val = st.sidebar.slider(
    "Filter range", 1.0, 10.0, (1.0, 5.0)
)

filtered = df[
    (df["multiplier"] >= min_val) &
    (df["multiplier"] <= max_val)
]

# METRICS
avg = filtered["multiplier"].mean()
low = (filtered["multiplier"] < 1.3).sum()
high = (filtered["multiplier"] > 2).sum()

col1, col2, col3 = st.columns(3)

col1.metric("Average", round(avg, 2))
col2.metric("Low (<1.3)", low)
col3.metric("High (>2)", high)

# LINE CHART

st.subheader("📈 Trend")
st.line_chart(filtered["multiplier"])

# HISTOGRAM
st.subheader("📊 Distribution")
st.bar_chart(filtered["multiplier"].value_counts())

# 🔥 STREAK DETECTION
st.subheader("🔥 Streaks")

streak = 0
max_streak = 0

for v in filtered["multiplier"]:
    if v < 1.3:
        streak += 1
        max_streak = max(max_streak, streak)
    else:
        streak = 0

st.write(f"Max low streak (<1.3): {max_streak}")

# 📉 VOLATILITY
st.subheader("📉 Volatility")

volatility = np.std(filtered["multiplier"])
st.write(f"Volatility: {round(volatility, 2)}")


if volatility > 1:
    st.error("High volatility ⚠️")
else:
    st.success("Stable zone ✅")

# 📋 RAW DATA
with st.expander("Show Data"):
    st.dataframe(filtered)

# AUTO REFRESH LOOP
time.sleep(refresh_rate)
st.rerun()

for v in filtered["multiplier"]:
    if v < 1.3:
        streak += 1
        max_streak = max(max_streak, streak)
    else:
        streak = 0

st.write(f"Max low streak (<1.3): {max_streak}")

# 📉 VOLATILITY
st.subheader("📉 Volatility")

volatility = np.std(filtered["multiplier"])
st.write(f"Volatility: {round(volatility, 2)}")


if volatility > 1:
    st.error("High volatility ⚠️")
else:
    st.success("Stable zone ✅")

# 📋 RAW DATA
with st.expander("Show Data"):
    st.dataframe(filtered)

# AUTO REFRESH LOOP
time.sleep(refresh_rate)
st.rerun()
