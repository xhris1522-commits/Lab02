# This creates the main landing page for the Streamlit application.
# Contains an introduction to the project and guide users to other pages.

# Import Streamlit
import streamlit as st

# st.set_page_config() is used to configure the page's appearance in the browser tab.
# It's good practice to set this as the first Streamlit command in your script.
st.set_page_config(
    page_title="CS 1301 Study Tracker",
    page_icon="🏠",
)

# WELCOME PAGE TITLE
st.title("Welcome to the CS 1301 Study Tracker 🧠")

# INTRODUCTORY TEXT
st.write("""
This interactive Streamlit app helps track your **CS 1301 study habits** 
and visualize your progress over time!

### 🔍 How to use this app:
- **📝 Survey Page**: Log your study sessions by entering your name, topic, hours, and focus level.  
  Your responses are saved automatically in `data.csv`.
- **📈 Visualizations Page**: Explore your study trends with dynamic graphs and compare your 
  progress to your goals stored in `data.json`.

### 🎯 Purpose
This dashboard is part of **CS 1301 Lab 2**, designed to help students 
learn about data collection, CSV/JSON handling, and interactive graphing 
with Streamlit.

Use the **sidebar on the left** to navigate between pages and start tracking your learning journey!
""")

# OPTIONAL: ADD AN IMAGE
# 1. Navigate to the 'images' folder in your Lab02 directory.
# 2. Place your image file (e.g., 'welcome_image.png') inside that folder.
# 3. Uncomment the line below and change the filename to match yours.
#
# st.image("images/welcome_image.png")
