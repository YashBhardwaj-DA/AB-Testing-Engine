import streamlit as st
import pandas as pd
import numpy as np
from scipy.stats import norm
import plotly.graph_objects as go

st.set_page_config(page_title="A/B Test Engine", layout="wide", page_icon="🧪")

st.title("🧪 A/B Testing Statistical Engine")
st.markdown("Determine if your experiment results are statistically significant.")

col1, col2 = st.columns(2)

with col1:
    st.header("🅰️ Control Group (Variant A)")
    vis_A = st.number_input("Total Visitors (A)", min_value=1, value=1000)
    conv_A = st.number_input("Total Conversions (A)", min_value=0, value=100)

with col2:
    st.header("🅱️ Test Group (Variant B)")
    vis_B = st.number_input("Total Visitors (B)", min_value=1, value=1050)
    conv_B = st.number_input("Total Conversions (B)", min_value=0, value=140)

st.markdown("---")

if st.button("🚀 Run Statistical Analysis", type="primary"):
    with st.spinner("Calculating Z-Score and P-Value..."):
        # Math Calculations
        rate_A = conv_A / vis_A
        rate_B = conv_B / vis_B
        
        # Pooled probability
        p_pool = (conv_A + conv_B) / (vis_A + vis_B)
        # Standard Error
        se = np.sqrt(p_pool * (1 - p_pool) * (1/vis_A + 1/vis_B))
        # Z-score
        z_score = (rate_B - rate_A) / se
        # P-value (Two-tailed)
        p_value = 2 * (1 - norm.cdf(abs(z_score)))
        
        # Results
        st.header("📊 Analysis Results")
        
        c1, c2, c3 = st.columns(3)
        c1.metric("Conversion Rate A", f"{rate_A * 100:.2f}%")
        c2.metric("Conversion Rate B", f"{rate_B * 100:.2f}%", f"{(rate_B - rate_A) * 100:.2f}% uplift")
        c3.metric("P-Value", f"{p_value:.4f}")
        
        if p_value < 0.05:
            st.success(f"✅ The difference is **Statistically Significant** (p < 0.05). Variant B is a winner!")
        else:
            st.warning(f"⚖️ The difference is **Not Statistically Significant** (p >= 0.05). More data needed, or no real difference exists.")

        # Plotly Bar Chart
        fig = go.Figure(data=[
            go.Bar(name='Variant A', x=['Variant A'], y=[rate_A * 100], marker_color='#FF0044'),
            go.Bar(name='Variant B', x=['Variant B'], y=[rate_B * 100], marker_color='#00FFCC')
        ])
        fig.update_layout(title="Conversion Rate Comparison", yaxis_title="Conversion Rate (%)", template="plotly_dark")
        st.plotly_chart(fig, use_container_width=True)
