import streamlit as st
import pandas as pd
try:
    import matplotlib.pyplot as plt
    # Set dark theme for chart
    plt.style.use('dark_background')
except ImportError:
    st.error("Matplotlib not installed. Please check requirements.txt")
    st.stop()

# Page config
st.set_page_config(page_title="Student Marks Analyzer", layout="centered")

# Title
st.title("📘 Student Marks Analyzer")
st.subheader("📝 Enter Student Details")

# Inputs
name = st.text_input("Student Name")
maths = st.number_input("Maths Marks", 0, 150, step=1)
computerscience = st.number_input("ComputerScience Marks", 0, 150, step=1)
english = st.number_input("English Marks", 0, 150, step=1)
python = st.number_input("Python Marks", 0, 150, step=1)
java = st.number_input("Java Marks", 0, 150, step=1)
physics = st.number_input("physics Marks", 0, 150, step=1)
chemistry = st.number_input("chemistry Marks", 0, 100, step=1)

# Analyze
if st.button("🔍 Analyze Result"):
    total = maths + computerscience + english + python + java + physics + chemistry
    percentage = round((total / 1000) * 100, 2)

    if percentage >= 80:
        grade = "A"
    elif percentage >= 60:
        grade = "B"
    elif percentage >= 40:
        grade = "C"
    else:
        grade = "F"

    st.markdown("---")
    st.subheader(f"🎓 Result for: {name}")

    st.subheader("✅ Obtained Marks")
    st.write(f"**Total Marks Obtained:** {total} / 1000")

    st.subheader("📈 Percentage")
    st.success(f"Your Percentage is: **{percentage}%**")

    st.subheader("🏅 Grade")
    st.info(f"Grade: **{grade}**")

    st.markdown("---")
    st.subheader("📊 Subject-wise Marks Chart")

    df = pd.DataFrame({
        "Subjects": ["Maths", "ComputerScience", "English", "Python", "Java", "Physics", "Chemistry"],
        "Marks": [maths, computerscience, english, python, java, physics, chemistry]
    })

    fig, ax = plt.subplots(figsize=(10, 6), dpi=100)
    bars = ax.bar(df["Subjects"], df["Marks"], color='#1f77b4', edgecolor='white')

    for bar in bars:
        yval = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2, yval + 2, f'{int(yval)}',
                ha='center', va='bottom', fontsize=9, color='white')

    ax.set_ylabel("Marks", fontsize=12, color='white')
    ax.set_xlabel("Subjects", fontsize=12, color='white')
    ax.set_title("Subject-wise Marks", fontsize=14, color='white')
    ax.tick_params(axis='x', labelrotation=30, labelsize=10, colors='white')
    ax.tick_params(axis='y', colors='white')
    ax.set_ylim(0, max(df["Marks"]) + 20)

    ax.set_facecolor("#222222")
    fig.patch.set_facecolor("#111111")
    ax.grid(color='gray', linestyle='--', linewidth=0.5, alpha=0.3)

    plt.tight_layout()
    st.pyplot(fig)
