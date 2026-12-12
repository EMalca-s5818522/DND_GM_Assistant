
import streamlit as st


# Configure the application
st.set_page_config(
    page_title="D&D GM Assistant",
    page_icon="🐉",
    layout="wide",
)


# Application title
st.title("🐉 D&D GM Assistant")

st.caption("Your personal Dungeon Master companion.")


# Sidebar navigation
st.sidebar.title("Campaign Manager")

st.sidebar.selectbox(
    "Select a campaign",
    ["No campaigns created yet"],
)


# Main application area
st.header("Welcome, Dungeon Master!")

st.write(
    """
    Welcome to your D&D GM Assistant.

    This application will eventually help you manage adventures,
    retrieve information, track campaign progression and access
    useful tools during your D&D sessions.
    """
)

st.info(
    "Your campaign workspace is currently empty. "
    "We'll start building its functionality soon!"
)
