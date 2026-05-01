import streamlit as st

st.set_page_config(page_title="My Portfolio", page_icon="💜")

# CUSTOM STYLE
st.markdown("""
<style>
.stApp {
    background-color: #DDEEFF;
}

h1, h2, h3, p, div, label {
    color: #000000 !important;
}

img {
    border: 6px solid #000000;
    border-radius: 25px;
    padding: 8px;
    box-shadow: 0px 4px 12px rgba(255,105,180,0.4);
}
</style>
""", unsafe_allow_html=True)

# HOME
st.title("✨ Welcome to My Portfolio")

st.header("Hello!, I'm SHANE HONEYLET BANIA 👋")
st.write("Building My Path in Computer Science | Developer 💻")

# IMAGE WITH FRAME
st.image("image.jpg", caption="My Portfolio Banner", width=300)

st.info("Welcome to my portfolio! Explore my work and skills.")

st.write("""
Navigate through my portfolio using the sidebar.

Sections included:
- Home
- About Me
- Skills
- Projects
- Contact
""")

# ABOUT ME
st.title("👤 About Me")

st.write("""
Computer Science Student dedicated to building impactful applications,
solving complex problems, and designing clean, intuitive interfaces.
""")

st.subheader("🎓 Education")
st.write("- BS Computer Science")
st.write("- DEBESMSCAT")

st.subheader("🎯 Goals")
st.write("- Becoming a Full-Stack Developer")
st.write("- Creating systems that empower students")
st.write("- Build impactful systems for students")
st.write("- Building systems that make student life easier")

# PROJECTS
st.title("📁 My Projects")

projects = {
    "Explore Aroroy": "Tourism, mapping, and guide booking platform.",
    "Brgy. Luy-a Prenatal System": "Prenatal check-up and booking system.",
    "Computer Lab Attendance System": "Attendance monitoring system for laboratories.",
    "Environmental Puzzle Game": "Interactive game promoting environmental awareness.",
}

for name, desc in projects.items():
    with st.expander(name):
        st.write(desc)

# SKILLS
st.title("💻 Skills")

st.subheader("Programming")
st.write("Python")
st.progress(80)

st.write("JavaScript")
st.progress(70)

st.write("PHP")
st.progress(20)

st.subheader("Design")
st.write("Canva / UI Design")
st.progress(85)

st.subheader("Tools")
st.write("- GitHub")
st.write("- VS Code")
st.write("- Streamlit")
st.write("- Canva")

# CONTACT
st.title("📞 Contact Me")

name = st.text_input("Name")
email = st.text_input("Email")
message = st.text_area("Message")

if st.button("Send"):
    if name and email and message:
        st.success("Message sent successfully! ✅")
    else:
        st.error("Please fill all fields.")

st.markdown("### 🌐 Social Links")
st.write("- GitHub: https://github.com/")
st.write("- Facebook: https://facebook.com/")

st.success("Simple Portfolio App using Streamlit 💜")