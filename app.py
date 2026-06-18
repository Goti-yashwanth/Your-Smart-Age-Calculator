import streamlit as st
from datetime import date

from utils.age_calculator import (
    calculate_age,
    total_days_lived,
    total_months_lived,
    total_weeks_lived,
    total_hours_lived,
    next_birthday_countdown,
    zodiac_sign
)

st.set_page_config(
    page_title="Age Calculator",
    page_icon="🎂",
    layout="centered"
)

st.title("🎂 Smart Age Calculator")

st.write(
    "Calculate your age with advanced statistics."
)

dob = st.date_input(
    "Select Your Date of Birth",
    min_value=date(1900, 1, 1),
    max_value=date.today()
)

if st.button("Calculate Age"):

    years, months, days = calculate_age(dob)

    st.success(
        f"🎉 Your Age: {years} Years, {months} Months, {days} Days"
    )

    st.info(
        f"📅 Total Days Lived: {total_days_lived(dob):,}"
    )

    st.info(
        f"🗓 Total Months Lived: {total_months_lived(dob):,}"
    )

    st.info(
        f"📆 Total Weeks Lived: {total_weeks_lived(dob):,}"
    )

    st.info(
        f"⏰ Total Hours Lived: {total_hours_lived(dob):,}"
    )

    st.warning(
        f"🎂 Days Until Next Birthday: {next_birthday_countdown(dob)}"
    )

    st.success(
        f"♈ Zodiac Sign: {zodiac_sign(dob.day, dob.month)}"
    )

    st.info(
        f"📍 Born On: {dob.strftime('%A')}"
    )

st.write("---")

st.caption(
    "Built with ❤️ using Python & Streamlit"
)