import streamlit as st

st.title("📁My Projects")

projects = {
    "Explore Aroroy": "Tourism, mapping, and guide booking platform.",
    "Brgy. Luy-a Prenatal System": "Prenatal check-up and booking system.",
    "Computer Lab Attendance System": "Attendance monitoring system for laboratories.",
    "Environmental Puzzle Game": "Interactive game promoting environmental awareness.",
}

for name, desc in projects.items():
    with st.expander(name):
        st.write(desc)