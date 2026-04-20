import streamlit as st

# Page Configuration
st.set_page_config(page_title="Solar Thermal Feasibility Tool", layout="centered")

# Header
st.title("Besaş Keles Dairy Plant Feasibility Tool")
st.markdown("---")

# Constant Value
AVAILABLE_ROOF = 2873.0

# User Inputs (Sliders)
load = st.slider("Daily Thermal Load (kWh):", min_value=1000, max_value=5000, value=2244, step=1)
irradiation = st.slider("Daily Irradiation (kWh/m²/day) - [Winter: 2.25 | Summer: 6.65]:", min_value=1.00, max_value=8.00, value=2.25, step=0.01)
efficiency = st.slider("System Efficiency (%):", min_value=30, max_value=80, value=60, step=1)

# Calculation
if irradiation > 0 and efficiency > 0:
    efficiency_decimal = efficiency / 100.0
    required_area = load / (irradiation * efficiency_decimal)
    utilization_percentage = (required_area / AVAILABLE_ROOF) * 100

    st.markdown("---")
    
    # Result Display
    st.subheader(f"Required Collector Area: **{required_area:.2f} m²**")
    
    # Progress Bar
    progress_value = min(utilization_percentage / 100, 1.0) # To prevent exceeding 1.0
    st.progress(progress_value)

    # Status Check and Warnings
    if required_area > AVAILABLE_ROOF:
        st.error(f"🚨 **WARNING:** Required area exceeds the available roof area ({AVAILABLE_ROOF} m²)!\n\n**Required capacity:** {utilization_percentage:.1f}%")
    else:
        st.success(f"✅ **FEASIBLE:** {utilization_percentage:.1f}% of the roof area ({AVAILABLE_ROOF} m²) is utilized.")