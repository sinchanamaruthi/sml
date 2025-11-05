import streamlit as st
import pandas as pd
from drift_utils import detect_drift, plot_distribution

# 🎨 Page config
st.set_page_config(
    page_title="📊 Distribution Drift Detector",
    layout="wide",
    page_icon="📈"
)

# 💫 Header
st.title("📈 Distribution Drift Detector")
st.caption("Identify statistical shifts in your data over time using KS & Chi-Square tests.")

# File upload
st.markdown("### 📤 Upload Dataset")
uploaded_file = st.file_uploader("Upload a CSV file", type=["csv"])

if uploaded_file:
    df = pd.read_csv(uploaded_file, parse_dates=True)
    st.success("✅ File uploaded successfully!")

    st.markdown("### 🧭 Configuration")
    with st.container():
        c1, c2, c3 = st.columns(3)
        with c1:
            time_col = st.selectbox("Select Time Column", df.columns)
        with c2:
            split_date = st.date_input("Split Date")
        with c3:
            alpha = st.slider("Significance Level (α)", 0.01, 0.10, 0.05)

    c4, c5 = st.columns(2)
    with c4:
        num_cols = st.multiselect(
            "Select Numeric Columns",
            df.select_dtypes(include=['int64', 'float64']).columns
        )
    with c5:
        cat_cols = st.multiselect(
            "Select Categorical Columns",
            df.select_dtypes(include=['object']).columns
        )

    # Drift detection button
    if st.button("🚀 Run Drift Detection"):
        with st.spinner("Analyzing drift..."):
            results = detect_drift(df, time_col, pd.to_datetime(split_date), num_cols, cat_cols, alpha)

        st.markdown("---")
        st.subheader("📊 Drift Detection Results")

        # ✅ Summary cards
        drift_count = len(results[results['drift']])
        stable_count = len(results) - drift_count
        col1, col2 = st.columns(2)
        col1.metric("⚠️ Drifted Features", drift_count)
        col2.metric("✅ Stable Features", stable_count)

        # 🎨 Styled results table
        def color_drift(val):
            color = 'background-color: #ffcccc' if val else 'background-color: #ccffcc'
            return color

        st.dataframe(
            results.style.map(color_drift, subset=['drift']).format({'p_value': '{:.3f}'})
        )

        # ⚡ Plots
        if len(num_cols) > 0:
            st.subheader("📉 Distribution Plots (Numeric Columns)")
            for col in num_cols:
                st.markdown(f"**{col}**")
                fig = plot_distribution(
                    df[df[time_col] < pd.to_datetime(split_date)],
                    df[df[time_col] >= pd.to_datetime(split_date)],
                    col
                )
                st.pyplot(fig)

        st.success("✅ Drift detection complete! You can export results as CSV below.")
        st.download_button(
            "📥 Download Drift Report",
            data=results.to_csv(index=False),
            file_name="drift_report.csv",
            mime="text/csv"
        )

else:
    st.info("👆 Upload a CSV file to begin drift analysis.")

