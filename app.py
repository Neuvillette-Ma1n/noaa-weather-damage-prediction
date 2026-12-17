import streamlit as st
import pandas as pd
import joblib

model = joblib.load("weather_damage_model.joblib")

st.set_page_config(
    page_title="Weather Damage Predictor",
    page_icon="🌩️"
)

st.title("Weather Event Property Damage Predictor")

st.write(
    "This educational application estimates recorded property "
    "damage from basic weather-event information."
)

st.warning(
    "Experimental student project only. Do not use these predictions "
    "for actual financial, insurance, emergency, or public-safety decisions."
)

st.subheader("Enter Weather Event Information")

event_type = st.text_input("Event Type", "Thunderstorm Wind")
state = st.text_input("State", "TEXAS")

month = st.selectbox(
    "Month",
    ["January", "February", "March", "April", "May", "June",
     "July", "August", "September", "October", "November", "December"]
)

day = st.number_input("Day of Month", min_value=1, max_value=31, value=15)
event_time = st.time_input("Event Start Time")

if st.button("Predict Property Damage"):
    if not event_type.strip() or not state.strip():
        st.error("Please enter an event type and state.")
    else:
        begin_time = event_time.hour * 100 + event_time.minute

        input_data = pd.DataFrame([{
            "EVENT_TYPE": event_type.strip(),
            "STATE": state.strip().upper(),
            "MONTH_NAME": month,
            "BEGIN_DAY": int(day),
            "BEGIN_TIME": begin_time
        }])

        try:
            prediction = max(0, float(model.predict(input_data)[0]))
            st.success("Prediction completed!")
            st.metric("Estimated Property Damage", f"${prediction:,.2f}")
            st.caption("This is an experimental model estimate, not a guaranteed damage amount.")
        except Exception as e:
            st.error(f"Prediction error: {e}")
