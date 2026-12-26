
import streamlit as st

# ==================================================
# PAYTRACK APPLICATION THEME
# ==================================================

APP_NAME = "PayTrack"

PRIMARY_COLOR = "#7966FF"
SECONDARY_COLOR = "#101A35"

BACKGROUND_COLOR = "#080F20"
SIDEBAR_COLOR = "#101A35"

TEXT_COLOR = "#F5F7FF"
MUTED_COLOR = "#9BA9C7"

SUCCESS_COLOR = "#20D6A2"
DANGER_COLOR = "#FF5378"


def apply_custom_theme():

    st.markdown("""
    <style>

    /* ==========================================
       GLOBAL APPLICATION
    ========================================== */

    .stApp {
        background:
            radial-gradient(
                circle at 85% 10%,
                rgba(99,91,255,0.12),
                transparent 30%
            ),
            linear-gradient(
                135deg,
                #080F20,
                #101A35,
                #17143A
            );

        color: #F5F7FF;
    }

    .block-container {
        max-width: 1500px;
        padding-top: 2rem;
        padding-bottom: 2rem;
    }

    [data-testid="stHeader"] {
        background: transparent;
    }

    /* ==========================================
       TYPOGRAPHY
    ========================================== */

    h1, h2, h3, h4 {
        color: #F5F7FF !important;
        font-weight: 700 !important;
        letter-spacing: -0.4px;
    }

    p {
        color: #C4CDE2;
    }

    small {
        color: #9BA9C7;
    }

    /* ==========================================
       SIDEBAR
    ========================================== */

    [data-testid="stSidebar"] {
        background: linear-gradient(
            180deg,
            #101A35,
            #151B3B,
            #17143A
        );

        border-right: 1px solid #29365B;
    }

    [data-testid="stSidebar"] h1,
    [data-testid="stSidebar"] h2,
    [data-testid="stSidebar"] h3,
    [data-testid="stSidebar"] p,
    [data-testid="stSidebar"] label {
        color: #F5F7FF !important;
    }

    [data-testid="stSidebar"] [data-testid="stRadio"] label {
        color: #D7DEF0 !important;
        font-weight: 500;
    }

    [data-testid="stSidebar"] [data-testid="stRadio"] label:hover {
        color: #A78BFA !important;
    }

    /* ==========================================
       BUTTONS
    ========================================== */

    .stButton > button,
    .stFormSubmitButton > button {
        background: linear-gradient(
            100deg,
            #635BFF,
            #A855F7
        );

        color: #FFFFFF !important;
        border: none;
        border-radius: 10px;
        min-height: 42px;
        font-weight: 650;
        transition: all 0.25s ease;
    }

    .stButton > button:hover,
    .stFormSubmitButton > button:hover {
        background: linear-gradient(
            100deg,
            #5148E5,
            #9333EA
        );

        box-shadow: 0 5px 20px rgba(124,92,255,0.35);
        transform: translateY(-1px);
    }

    /* ==========================================
       INPUT FIELDS
    ========================================== */

    .stTextInput input,
    .stNumberInput input,
    .stDateInput input,
    .stTimeInput input,
    .stTextArea textarea {
        background-color: #151F3B !important;
        color: #FFFFFF !important;
        border: 1px solid #34446C !important;
        border-radius: 9px !important;
    }

    .stTextInput input::placeholder,
    .stNumberInput input::placeholder,
    .stTextArea textarea::placeholder {
        color: #8290AE !important;
    }

    .stTextInput input:focus,
    .stNumberInput input:focus,
    .stDateInput input:focus,
    .stTextArea textarea:focus {
        border-color: #8B78FF !important;
        box-shadow: 0 0 0 1px #8B78FF !important;
    }

    /* ==========================================
       SELECTBOX AND MULTISELECT
    ========================================== */

    [data-baseweb="select"] > div {
        background-color: #151F3B !important;
        border-color: #34446C !important;
        color: #FFFFFF !important;
        border-radius: 9px !important;
    }

    [data-baseweb="select"] * {
        color: #FFFFFF !important;
    }

    [data-baseweb="popover"] {
        background: #172443 !important;
        border: 1px solid #34446C !important;
    }

    [role="option"] {
        background: #172443 !important;
        color: #FFFFFF !important;
    }

    [role="option"]:hover {
        background: #34446C !important;
    }

    /* ==========================================
       METRIC CARDS
    ========================================== */

    [data-testid="stMetric"] {
        background: linear-gradient(
            145deg,
            #172443,
            #20244B
        );

        border: 1px solid #34446C;
        padding: 20px;
        border-radius: 15px;

        box-shadow: 0 8px 25px rgba(0,0,0,0.18);

        transition: all 0.25s ease;
    }

    [data-testid="stMetric"]:hover {
        border-color: #7966FF;
        transform: translateY(-2px);
    }

    [data-testid="stMetricLabel"] {
        color: #AAB8D8 !important;
    }

    [data-testid="stMetricValue"] {
        color: #FFFFFF !important;
        font-weight: 750;
    }

    [data-testid="stMetricDelta"] {
        color: #20D6A2 !important;
    }

    /* ==========================================
       CONTAINERS AND CARDS
    ========================================== */

    [data-testid="stVerticalBlockBorderWrapper"] {
        background: rgba(23,36,67,0.55);
        border: 1px solid #34446C;
        border-radius: 14px;
    }

    /* ==========================================
       DATA TABLES
    ========================================== */

    [data-testid="stDataFrame"],
    [data-testid="stTable"] {
        border: 1px solid #34446C;
        border-radius: 12px;
        overflow: hidden;
    }

    /* ==========================================
       TABS
    ========================================== */

    .stTabs [data-baseweb="tab"] {
        color: #C4CDE2 !important;
        font-weight: 600;
    }

    .stTabs [aria-selected="true"] {
        color: #A78BFA !important;
    }

    .stTabs [data-baseweb="tab-highlight"] {
        background: #8B78FF !important;
    }

    /* ==========================================
       CHECKBOX AND RADIO
    ========================================== */

    [data-testid="stCheckbox"] label,
    [data-testid="stRadio"] label {
        color: #D7DEF0 !important;
    }

    /* ==========================================
       ALERTS
    ========================================== */

    [data-testid="stAlert"] {
        border-radius: 10px;
    }

    /* ==========================================
       DIVIDERS
    ========================================== */

    hr {
        border-color: #29365B !important;
    }

    /* ==========================================
       SCROLLBAR
    ========================================== */

    ::-webkit-scrollbar {
        width: 7px;
        height: 7px;
    }

    ::-webkit-scrollbar-track {
        background: #101A35;
    }

    ::-webkit-scrollbar-thumb {
        background: #635BFF;
        border-radius: 10px;
    }

    ::-webkit-scrollbar-thumb:hover {
        background: #A855F7;
    }

    /* ==========================================
       RESPONSIVE
    ========================================== */

    @media (max-width: 768px) {

        .block-container {
            padding: 1rem;
        }

        [data-testid="stMetric"] {
            padding: 14px;
        }

    }

    </style>
    """, unsafe_allow_html=True)
