import streamlit as st
import sqlite3

# Database connection
conn = sqlite3.connect("users.db", check_same_thread=False)
c = conn.cursor()

# Create table
c.execute("""
CREATE TABLE IF NOT EXISTS users(
name TEXT,
email TEXT,
password TEXT,
skills TEXT
)
""")
conn.commit()

# Page title
st.title("🚀 Fresh Start Job Finder")

menu = ["Home","Signup","Login","Jobs"]
choice = st.sidebar.selectbox("Menu",menu)

# ---------------- HOME ----------------
if choice == "Home":

    st.header("Find Your First Tech Job")

    st.write("""
Fresh Start helps **freshers and unemployed people**
find **IT, AI and Software jobs** from platforms like:
""")

    st.write("• ")
    st.write("• ")
    st.write("• ")

# ---------------- SIGNUP ----------------
elif choice == "Signup":

    st.subheader("Create Account")

    name = st.text_input("Name")
    email = st.text_input("Email")
    password = st.text_input("Password", type="password")
    skills = st.text_input("Skills")

    if st.button("Signup"):

        c.execute("INSERT INTO users VALUES(?,?,?,?)",(name,email,password,skills))
        conn.commit()

        st.success("Account Created Successfully!")

# ---------------- LOGIN ----------------
elif choice == "Login":

    st.subheader("Login")

    email = st.text_input("Email")
    password = st.text_input("Password", type="password")

    if st.button("Login"):

        c.execute("SELECT * FROM users WHERE email=? AND password=?", (email,password))
        data = c.fetchone()

        if data:
            st.success("Login Successful")
        else:
            st.error("Invalid Login")

# ---------------- JOBS ----------------
elif choice == "Jobs":

    st.header("💼 Latest Jobs")

    search = st.text_input("Search Job Role")

    jobs = [
        {
            "role": "Python Developer",
            "company": "Google",
            "location": "Hyderabad",
            "link": "https://www.linkedin.com/jobs/search/?keywords=python%20developer"
        },
        {
            "role": "AI Engineer",
            "company": "Microsoft",
            "location": "Bangalore",
            "link": "https://www.naukri.com/ai-engineer-jobs"
        },
        {
            "role": "Data Analyst",
            "company": "Amazon",
            "location": "Remote",
            "link": "https://internshala.com/jobs/data-analyst-jobs"
        }
    ]

    for job in jobs:

        if search.lower() in job["role"].lower() or search == "":

            with st.container():

                st.subheader(job["role"])

                st.write("🏢 Company:", job["company"])
                st.write("📍 Location:", job["location"])

                st.markdown(
                    f"[🚀 Apply Now]({job['link']})",
                    unsafe_allow_html=True
                )

                st.divider()