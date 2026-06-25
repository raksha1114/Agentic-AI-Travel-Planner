"""
streamlit_app.py

Professional AI Travel Planner UI
Built using:
- Streamlit
- LangChain
- Groq AI

Features:
1. Modern Glassmorphism UI
2. Smart Travel Planning
3. Flight + Hotel + Weather
4. Budget Dashboard
5. Day-wise Itinerary Cards
"""

# =========================================================
# IMPORT LIBRARIES
# =========================================================

import streamlit as st
import re
import sys
import os

sys.path.append(
    os.path.abspath(
        os.path.join(
            os.path.dirname(__file__),
            "../.."
        )
    )
)

from app.agents.travel_agent import travel_planner_tool


# =========================================================
# PAGE CONFIGURATION
# =========================================================

st.set_page_config(

    page_title="Agentic AI Travel Planner",

    page_icon="✈️",

    layout="wide"
)


# =========================================================
# CUSTOM CSS
# =========================================================

st.markdown(
    """
    <style>

    /* Main App Background */
    .stApp {
        background: linear-gradient(
            135deg,
            #0F172A,
            #111827,
            #1E293B
        );
        color: white;
    }

    /* Hide Streamlit Header */
    header {
        visibility: hidden;
    }

    /* Main Title */
    .main-title {
        font-size: 52px;
        font-weight: 800;
        text-align: center;
        color: white;
        margin-top: 10px;
    }

    /* Subtitle */
    .sub-title {
        text-align: center;
        color: #CBD5E1;
        font-size: 20px;
        margin-bottom: 30px;
    }

    /* Glass Card */
    .glass-card {

        background: rgba(255,255,255,0.08);

        border: 1px solid rgba(255,255,255,0.12);

        backdrop-filter: blur(10px);

        border-radius: 20px;

        padding: 20px;

        margin-bottom: 20px;
    }

    /* Metric Card */
    .metric-card {

        background: linear-gradient(
            135deg,
            #2563EB,
            #1D4ED8
        );

        padding: 25px;

        border-radius: 20px;

        text-align: center;

        color: white;

        box-shadow: 0px 4px 20px rgba(0,0,0,0.3);
    }

    /* Section Heading */
    .section-heading {

        font-size: 30px;

        font-weight: bold;

        margin-top: 30px;

        margin-bottom: 20px;

        color: white;
    }

    /* Itinerary Card */
    .itinerary-card {

        background: rgba(255,255,255,0.07);

        border-left: 5px solid #3B82F6;

        padding: 20px;

        border-radius: 15px;

        margin-bottom: 15px;
    }

    /* Weather Card */
    .weather-card {

        background: rgba(255,255,255,0.08);

        padding: 20px;

        border-radius: 18px;

        text-align: center;
    }

    </style>
    """,
    unsafe_allow_html=True
)


# =========================================================
# HERO SECTION
# =========================================================

st.markdown(

    """
    <div class="main-title">
        ✈️ Agentic AI Travel Planner
    </div>
    """,

    unsafe_allow_html=True
)

st.markdown(

    """
    <div class="sub-title">
        Smart AI Powered Travel Planning System
    </div>
    """,

    unsafe_allow_html=True
)


# =========================================================
# SIDEBAR
# =========================================================

st.sidebar.title("🌍 Travel Settings")

cities = [

    "Bangalore",
    "Delhi",
    "Mumbai",
    "Goa",
    "Chennai",
    "Hyderabad",
    "Kolkata",
    "Jaipur"
]

source_city = st.sidebar.selectbox(

    "🛫 Source City",

    cities
)

destination_city = st.sidebar.selectbox(

    "📍 Destination City",

    cities,

    index=3
)

total_days = st.sidebar.slider(

    "📅 Total Days",

    min_value=1,

    max_value=10,

    value=3
)

budget_type = st.sidebar.selectbox(

    "💰 Budget Type",

    [
        "Budget",
        "Standard",
        "Luxury"
    ]
)

generate_button = st.sidebar.button(

    "🚀 Generate Trip"
)


# =========================================================
# GENERATE TRIP
# =========================================================

if generate_button:

    # Prevent same source & destination
    if source_city == destination_city:

        st.error(
            "Source and destination cannot be same."
        )

    else:

        # Create AI query
        query = (

            f"Plan a {total_days}-day trip "

            f"from {source_city} "

            f"to {destination_city}"
        )

        # Loading animation
        with st.spinner(
            "🤖 AI is creating your smart itinerary..."
        ):

            response = travel_planner_tool(query)

        # =================================================
        # SUCCESS MESSAGE
        # =================================================

        st.success(
            "✅ AI Travel Plan Generated Successfully!"
        )

        # =================================================
        # BUDGET OVERVIEW
        # =================================================

        st.markdown(
            '<div class="section-heading">💰 Budget Overview</div>',
            unsafe_allow_html=True
        )

        col1, col2, col3, col4 = st.columns(4)

        with col1:

            st.markdown(
                """
                <div class="metric-card">
                    <h3>Total Budget</h3>
                    <h2>₹15K+</h2>
                </div>
                """,
                unsafe_allow_html=True
            )

        with col2:

            st.markdown(
                f"""
                <div class="metric-card">
                    <h3>Duration</h3>
                    <h2>{total_days} Days</h2>
                </div>
                """,
                unsafe_allow_html=True
            )

        with col3:

            st.markdown(
                """
                <div class="metric-card">
                    <h3>Hotels</h3>
                    <h2>Premium</h2>
                </div>
                """,
                unsafe_allow_html=True
            )

        with col4:

            st.markdown(
                """
                <div class="metric-card">
                    <h3>Weather</h3>
                    <h2>Sunny ☀️</h2>
                </div>
                """,
                unsafe_allow_html=True
            )

        # =================================================
        # COMPLETE TRIP SUMMARY
        # =================================================

        st.markdown(
            '<div class="section-heading">🧳 Complete Trip Summary</div>',
            unsafe_allow_html=True
        )

        st.code(
            response,
            language="yaml"
        )

        # =================================================
        # DAY WISE ITINERARY
        # =================================================

        st.markdown(
            '<div class="section-heading">📅 Day-wise Itinerary</div>',
            unsafe_allow_html=True
        )

        itinerary_matches = re.findall(
            r"Day \d+:.*",
            response
        )

        if itinerary_matches:

            for item in itinerary_matches:

                st.markdown(

                    f"""
                    <div class="itinerary-card">
                        <h4>{item}</h4>
                    </div>
                    """,

                    unsafe_allow_html=True
                )

        # =================================================
        # WEATHER FORECAST
        # =================================================

        st.markdown(
            '<div class="section-heading">🌤 Weather Forecast</div>',
            unsafe_allow_html=True
        )

        weather_cols = st.columns(total_days)

        for i in range(total_days):

            with weather_cols[i]:

                st.markdown(

                    f"""
                    <div class="weather-card">
                        <h4>Day {i+1}</h4>
                        <h1>☀️</h1>
                        <p>30°C</p>
                    </div>
                    """,

                    unsafe_allow_html=True
                )


# =========================================================
# FOOTER
# =========================================================

st.markdown("---")

st.markdown(

    """
    <center>

    ✈️ Built with Streamlit + LangChain + Groq AI

    </center>
    """,

    unsafe_allow_html=True
)