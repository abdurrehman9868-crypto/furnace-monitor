import streamlit as st
from monitor import *

st.title("Smart Manufacturing Performance Monitoring: Furnace Cooling")
name = st.sidebar.radio("Cycle", ["faulty", "healthy"])
t, T = load(name + ".csv")
r = analyse(t, T)
{"NORMAL": st.success, "WARNING": st.warning, "CRITICAL": st.error}[r["status"]]("Status: " + r["status"])
a, b, c = st.columns(3)
a.metric("Recent cooling constant (1/min)", f"{r['k']:.4f}")
b.metric("200 C reached / forecast (min)", "n/a" if r["ready"] is None else f"{r['ready']:.0f}")
c.metric("Alerts", len(r["alerts"]))
st.line_chart({"Measured": T, "Expected (RK4)": r["expected"]})
st.subheader("Cooling rate (C/min)")
st.line_chart({"minute": t[1:-1], "rate": r["rate"]}, x="minute", y="rate")
st.dataframe([{"minute": m, "level": l, "deviation_C": d} for m, l, d in r["alerts"]])
st.caption("Decision support prototype only. It does not certify furnace safety.")
