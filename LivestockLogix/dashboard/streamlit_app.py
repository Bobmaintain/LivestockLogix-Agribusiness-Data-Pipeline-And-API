import os 
import requests 
import pandas as pd 
import streamlit as st

BASE=os.getenv("LIVESTOCKLOGIX_API_URL", "http://127.0.0.1:8000")

st.set_page_config(page_title = "LivestockLogix", layout = "wide")
st.title("LivestockLogix | Agribusiness Operations")
st.caption("Telemetry dashboard. Synthetic records are explicitly labelled by the simulator.")

try:
    d = requests.get(BASE+"/api/v1/analytics/summary", timeout=5) 
    d.raise_for_status() 
    
    s=d.json()
    
    c = st.columns(4)
    c[0].metric("Records", s["total_records"]) 
    c[1].metric("Anomalies", s["anomaly_records"])
    c[2].metric("Anomaly rate", f'{s["anomaly_rate_pct"]}%') 
    c[3].metric("Assets", s["unique_assets"])
    
    r = requests.get(BASE+"/api/v1/telemetry/", params={"limit":500}, timeout=5) 
    r.raise_for_status()
    rows = r.json()
    
    if rows:
        df = pd.DataFrame(rows) 
        st.subheader("Recent telemetry") 
        st.dataframe(df,use_container_width=True)
        st.subheader("Average temperature by asset") 
        st.bar_chart(df.groupby("asset_id")["temperature_c"].mean())
    else: st.info("No records yet. Run the simulator.")
    
except requests.RequestException as e:
    st.error(f"API unavailable at {BASE}: {e}")
