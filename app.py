import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# 🎨 Custom CSS Styling
st.markdown("""
<style>
.stApp {
    background: linear-gradient(to right, #74ebd5, #ACB6E5);
}

h1 {
    color: #2c3e50;
    text-align: center;
}

.stButton>button {
    background-color: #ff6f61;
    color: white;
    border-radius: 10px;
    height: 3em;
    width: 100%;
}

.stButton>button:hover {
    background-color: #ff3b2e;
}
</style>
""", unsafe_allow_html=True)

# 🏷 Title
st.markdown("<h1>📚 Student Study Planner</h1>", unsafe_allow_html=True)

# 📦 Initialize Data
if "data" not in st.session_state:
    st.session_state.data = pd.DataFrame(columns=["Subject", "Hours"])

# 📌 Sidebar Menu
st.sidebar.title("📌 Menu")
option = st.sidebar.selectbox("Select Option", ["Add", "View", "Delete", "Charts"])

# ➕ Add Section
if option == "Add":
    st.markdown("<h2 style='color:#ff5733;'>➕ Add Study Plan</h2>", unsafe_allow_html=True)

    subject = st.text_input("Enter Subject")
    hours = st.number_input("Enter Study Hours", min_value=1, max_value=24)

    if st.button("Add Subject"):
        if subject:
            new_data = pd.DataFrame([[subject, hours]], columns=["Subject", "Hours"])
            st.session_state.data = pd.concat([st.session_state.data, new_data], ignore_index=True)
            st.success("✅ Subject added successfully!")
        else:
            st.error("❌ Please enter subject name")

# 📋 View Section
elif option == "View":
    st.markdown("<h2 style='color:#28a745;'>📋 Your Study Plan</h2>", unsafe_allow_html=True)

    if not st.session_state.data.empty:
        st.dataframe(st.session_state.data)
    else:
        st.warning("⚠️ No data available")

# ❌ Delete Section
elif option == "Delete":
    st.markdown("<h2 style='color:#dc3545;'>❌ Delete Subject</h2>", unsafe_allow_html=True)

    if not st.session_state.data.empty:
        subject_to_delete = st.selectbox("Select Subject", st.session_state.data["Subject"])

        if st.button("Delete"):
            st.session_state.data = st.session_state.data[
                st.session_state.data["Subject"] != subject_to_delete
            ]
            st.success("✅ Deleted successfully!")
    else:
        st.warning("⚠️ No data to delete")

# 📊 Charts Section
elif option == "Charts":
    st.markdown("<h2 style='color:#007bff;'>📊 Study Charts</h2>", unsafe_allow_html=True)

    if not st.session_state.data.empty:

        chart_type = st.selectbox(
            "Choose Chart Type",
            ["Bar Chart", "Pie Chart", "Line Chart"]
        )

        fig, ax = plt.subplots()

        if chart_type == "Bar Chart":
            ax.bar(st.session_state.data["Subject"], st.session_state.data["Hours"])
            ax.set_title("Bar Chart")

        elif chart_type == "Pie Chart":
            ax.pie(
                st.session_state.data["Hours"],
                labels=st.session_state.data["Subject"],
                autopct="%1.1f%%"
            )
            ax.set_title("Pie Chart")

        elif chart_type == "Line Chart":
            ax.plot(st.session_state.data["Subject"], st.session_state.data["Hours"], marker='o')
            ax.set_title("Line Chart")

        ax.set_facecolor("#f8f9fa")
        fig.patch.set_facecolor("#e3f2fd")

        st.pyplot(fig)

        # 📈 Statistics
        st.markdown("### 📈 Statistics")
        total = st.session_state.data["Hours"].sum()
        avg = st.session_state.data["Hours"].mean()

        st.write(f"**Total Study Hours:** {total}")
        st.write(f"**Average Study Hours:** {avg:.2f}")

        max_row = st.session_state.data.loc[st.session_state.data["Hours"].idxmax()]
        st.write(f"**Top Subject:** {max_row['Subject']} ({max_row['Hours']} hrs)")

    else:
        st.warning("⚠️ Add data to see charts")