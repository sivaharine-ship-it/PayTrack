
import streamlit as st
from textwrap import dedent
from html import escape

from config.settings import apply_custom_theme
from auth.authentication import create_account, authenticate_user

from database.db_connection import initialize_database

from dashboard.overview import show_overview
from dashboard.transactions import show_transactions
from dashboard.user_analysis import show_user_analysis
from dashboard.model_insights import show_model_insights
from dashboard.advanced_pages import (
    show_spending_analytics,
    show_ml_predictions,
    show_anomaly_detection,
    show_user_behaviour,
    show_budget_savings,
    show_ai_financial_assistant,
    show_reports_export,
    show_settings_profile,
)


# =========================================================
# PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="PayTrack | Digital Payment Analyzer",
    layout="wide",
    initial_sidebar_state="expanded"
)

apply_custom_theme()

# PAYTRACK GLOBAL THEME: BLACK BACKGROUND + GOLD ACCENTS + WHITE TEXT
st.html("""
<style>
:root { color-scheme: dark; }

html, body, .stApp,
[data-testid="stAppViewContainer"],
[data-testid="stMain"],
[data-testid="stMainBlockContainer"],
[data-testid="stHeader"],
[data-testid="stSidebar"],
[data-testid="stSidebarContent"],
[data-testid="stBottom"],
[data-testid="stVerticalBlock"],
[data-testid="stHorizontalBlock"],
[data-testid="stColumn"],
[data-testid="stContainer"],
[data-testid="stExpander"],
[data-testid="stDialog"] {
    background: #080808 !important;
    color: #FFFFFF !important;
}

[data-testid="stHeader"] { background: #080808 !important; }
[data-testid="stSidebar"] {
    background: #0B0B0B !important;
    border-right: 1px solid #B58A2B !important;
}

h1, h2, h3, h4, h5, h6,
p, label, span, li,
[data-testid="stMarkdownContainer"],
[data-testid="stMarkdownContainer"] p,
[data-testid="stWidgetLabel"],
[data-testid="stWidgetLabel"] p {
    color: #FFFFFF !important;
}

a { color: #E0B84F !important; }

input, textarea,
[data-baseweb="input"] input,
[data-baseweb="textarea"] textarea,
[data-baseweb="select"] > div {
    background: #151515 !important;
    color: #FFFFFF !important;
    border: 1px solid #9A762B !important;
    -webkit-text-fill-color: #FFFFFF !important;
}
input::placeholder, textarea::placeholder {
    color: #BDBDBD !important;
    -webkit-text-fill-color: #BDBDBD !important;
}

[data-testid="stButton"] button,
[data-testid="stDownloadButton"] button,
[data-testid="stFormSubmitButton"] button {
    background: #171717 !important;
    color: #FFFFFF !important;
    border: 1px solid #D4AF37 !important;
    border-radius: 9px !important;
}
[data-testid="stButton"] button:hover,
[data-testid="stDownloadButton"] button:hover,
[data-testid="stFormSubmitButton"] button:hover {
    background: #493715 !important;
    color: #FFFFFF !important;
    border-color: #F0CF70 !important;
}

[data-testid="stAlert"] {
    background: #171717 !important;
    border: 1px solid #D4AF37 !important;
    color: #FFFFFF !important;
}
[data-testid="stAlert"] * { color: #FFFFFF !important; }

[data-testid="stMetric"],
[data-testid="stDataFrame"],
[data-testid="stTable"] {
    background: #111111 !important;
    color: #FFFFFF !important;
    border-color: #806020 !important;
}
[data-testid="stMetric"] * ,
[data-testid="stDataFrame"] *,
[data-testid="stTable"] * { color: #FFFFFF !important; }

[data-testid="stTabs"] [role="tab"] { color: #FFFFFF !important; }
[data-testid="stTabs"] [role="tab"][aria-selected="true"] {
    color: #E0B84F !important;
    border-bottom-color: #D4AF37 !important;
}

hr, [data-testid="stDivider"] { border-color: #8C6A25 !important; }

.js-plotly-plot, .plot-container, .plotly, .svg-container {
    background: #080808 !important;
}
.js-plotly-plot .plotly text,
.js-plotly-plot .xtick text,
.js-plotly-plot .ytick text,
.js-plotly-plot .legend text,
.js-plotly-plot .gtitle,
.js-plotly-plot .g-xtitle text,
.js-plotly-plot .g-ytitle text,
.js-plotly-plot .annotation-text {
    fill: #FFFFFF !important;
    color: #FFFFFF !important;
}
</style>
""")

initialize_database()


# =========================================================
# SESSION STATE
# =========================================================

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "user_id" not in st.session_state:
    st.session_state.user_id = None

if "username" not in st.session_state:
    st.session_state.username = None


# =========================================================
# HTML RENDER FUNCTION
# =========================================================

def render_html(content):
    st.html(dedent(content).strip())


# =========================================================
# AUTHENTICATION PAGE
# =========================================================

def authentication_page():

    render_html("""
    <style>

    .stApp {
        background: #080808 !important;
        color: #FFFFFF !important;
    }

    [data-testid="stHeader"] {
        background: transparent;
    }

    .block-container {
        max-width: 1250px;
        padding-top: 2rem;
        padding-bottom: 2rem;
    }

    .st-key-auth-left {
        background: linear-gradient(
            145deg,
            #101827,
            #080F1D
        );
        border: 1px solid #26334B;
        border-radius: 22px 0 0 22px;
        min-height: 690px;
        padding: 35px 42px;
    }

    .st-key-auth-right {
        background: linear-gradient(
            145deg,
            #3C91F5,
            #6463EC,
            #A28AEF
        );
        border: 1px solid rgba(255,255,255,0.15);
        border-radius: 0 22px 22px 0;
        min-height: 690px;
        padding: 35px;
    }

    .login-brand {
        color: white;
        font-size: 29px;
        font-weight: 800;
        margin-bottom: 65px;
    }

    .login-brand span {
        color: #879CFF;
    }

    .login-heading {
        color: white;
        font-size: 30px;
        font-weight: 750;
        text-align: center;
        margin-bottom: 8px;
    }

    .login-subtitle {
        color: #AAB8D8;
        font-size: 13px;
        text-align: center;
        margin-bottom: 25px;
    }

    .social-row {
        display: flex;
        justify-content: center;
        gap: 50px;
        margin: 28px 0;
        font-size: 22px;
        font-weight: bold;
    }

    .social-icon {
        color: white;
    }

    .login-divider {
        display: flex;
        align-items: center;
        gap: 15px;
        color: #8796B8;
        font-size: 11px;
        margin: 25px 0;
    }

    .login-divider:before,
    .login-divider:after {
        content: "";
        flex: 1;
        height: 1px;
        background: #29364D;
    }

    /* Social sign-in buttons */
    .st-key-auth-left [class*="st-key-social_google"] button,
    .st-key-auth-left [class*="st-key-social_apple"] button,
    .st-key-auth-left [class*="st-key-social_facebook"] button {
        min-height: 46px !important;
        height: 46px !important;
        border: 1px solid #34415B !important;
        border-radius: 10px !important;
        background: #172237 !important;
        color: #FFFFFF !important;
        font-size: 22px !important;
        font-weight: 800 !important;
        display: flex !important;
        align-items: center !important;
        justify-content: center !important;
    }
    .st-key-auth-left [class*="st-key-social_google"] button:hover,
    .st-key-auth-left [class*="st-key-social_apple"] button:hover,
    .st-key-auth-left [class*="st-key-social_facebook"] button:hover {
        background: #263653 !important;
        border-color: #879CFF !important;
    }
    .st-key-auth-left [class*="st-key-social_google"] button p,
    .st-key-auth-left [class*="st-key-social_facebook"] button p {
        color: #FFFFFF !important;
        font-size: 22px !important;
        font-weight: 800 !important;
    }
    /* Apple logo is drawn on the button itself so it remains visible
       even when the browser does not support the Apple Unicode character. */
    .st-key-auth-left [class*="st-key-social_apple"] button {
        font-size: 0 !important;
        position: relative !important;
    }
    .st-key-auth-left [class*="st-key-social_apple"] button::before {
        content: "";
        display: block;
        width: 21px;
        height: 25px;
        position: absolute !important;
        left: 50% !important;
        top: 50% !important;
        transform: translate(-50%, -50%) !important;
        background: url("data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyOCI+PHBhdGggZmlsbD0iI2ZmZiIgZD0iTTE3LjggMTQuOGMwLTMgMi40LTQuNSAyLjUtNC42LTEuNC0yLjEtMy43LTIuNC00LjUtMi40LTEuOS0uMi0zLjcgMS4xLTQuNyAxLjEtMSAwLTIuNS0xLjEtNC4xLTEuMS0yLjEgMC00LjEgMS4yLTUuMiAzLjEtMi4yIDMuOC0uNiA5LjUgMS41IDEyLjYgMSAxLjUgMi4yIDMuMiAzLjggMy4xIDEuNS0uMSAyLjEtMSA0LTFzMi41IDEgNC4xIDFjMS43IDAgMi43LTEuNSAzLjctMyAxLjItMS43IDEuNy0zLjQgMS43LTMuNS0uMSAwLTIuOC0xLjEtMi44LTUuM3pNMTQuNyA1LjhjLjktMS4xIDEuNS0yLjYgMS4zLTQuMS0xLjMuMS0yLjkuOS0zLjggMi0uOCAxLTEuNSAyLjUtMS4zIDQgMS41LjEgMi45LS43IDMuOC0xLjl6Ii8+PC9zdmc+") center / contain no-repeat;
        flex: 0 0 21px;
    }

    .st-key-auth-left [data-testid="stTextInput"] label {
        color: #AEBBD2;
        font-size: 12px;
        font-weight: 600;
    }

    .st-key-auth-left [data-testid="stTextInput"] input {
        background: #172237;
        color: white;
        border: 1px solid #34415B;
        border-radius: 9px;
        min-height: 45px;
    }

    .st-key-auth-left [data-testid="stCheckbox"] label {
        color: #AEBBD2;
    }

    .st-key-auth-left .stFormSubmitButton button {
        background: linear-gradient(
            90deg,
            #9A75F3,
            #7778F5
        );
        color: white;
        border: none;
        border-radius: 25px;
        min-height: 47px;
        font-weight: 700;
    }

    .st-key-auth-left .stTabs [data-baseweb="tab"] {
        color: #AEBBD2;
        font-weight: 600;
    }

    .st-key-auth-left .stTabs [aria-selected="true"] {
        color: #A88AFF;
    }

    .promo-panel {
        color: white;
        text-align: center;
        padding: 65px 12px 30px;
    }

    .promo-navigation {
        display: flex;
        justify-content: center;
        align-items: center;
        gap: 18px;
        margin: 0 auto 52px;
        max-width: 260px;
    }

    .st-key-auth-right [data-testid="stButton"] button {
        width: 46px !important;
        min-width: 46px !important;
        height: 46px !important;
        min-height: 46px !important;
        padding: 0 !important;
        border-radius: 50% !important;
        background: #242424 !important;
        color: #F5D77F !important;
        border: 1px solid #8C6A25 !important;
        font-size: 22px !important;
        font-weight: 700 !important;
        line-height: 1 !important;
    }

    .st-key-auth-right [data-testid="stButton"] button:hover {
        background: #4A3815 !important;
        border-color: #F0CF70 !important;
        color: #FFFFFF !important;
    }

    .promo-dots {
        display: flex;
        justify-content: center;
        align-items: center;
        gap: 10px;
        margin: 15px auto 48px;
    }

    .promo-dot {
        width: 8px;
        height: 8px;
        border-radius: 50%;
        background: #777777;
        display: inline-block;
    }

    .promo-dot.active {
        width: 12px;
        height: 12px;
        background: #D4AF37;
        box-shadow: 0 0 0 5px rgba(212,175,55,.13);
    }

    .promo-circle {
        width: 40px;
        height: 40px;
        border-radius: 50%;
        display: flex;
        align-items: center;
        justify-content: center;
        background: rgba(255,255,255,0.18);
        border: 1px solid rgba(255,255,255,0.4);
        font-size: 19px;
    }

    .promo-circle.active {
        width: 48px;
        height: 48px;
        background: white;
        color: #6459D8;
    }

    .transaction-card {
        display: flex;
        justify-content: space-between;
        align-items: center;
        background: white;
        color: #33415E;
        padding: 18px;
        border-radius: 15px;
        margin: 0 auto 55px;
        max-width: 360px;
    }

    .transaction-left {
        display: flex;
        align-items: center;
        gap: 12px;
        text-align: left;
    }

    .transaction-symbol {
        width: 52px;
        height: 52px;
        flex: 0 0 52px;
        border-radius: 15px;
        background: linear-gradient(145deg, #1C2D53, #10182D);
        border: 1px solid #5267A5;
        display: flex;
        align-items: center;
        justify-content: center;
        box-shadow: 0 5px 15px rgba(25, 35, 70, .22);
    }

    .transaction-symbol .mini-wallet {
        width: 34px;
        height: 25px;
        position: relative;
        display: block;
        border-radius: 6px;
        background: linear-gradient(120deg, #35D6F5, #7966FF);
        border: 1px solid rgba(255,255,255,.75);
        box-shadow: 0 2px 7px rgba(53,214,245,.22);
    }

    .transaction-symbol .mini-wallet:before {
        content: "";
        position: absolute;
        left: 0;
        right: 0;
        top: 7px;
        height: 4px;
        background: #FFFFFF;
        opacity: .95;
    }

    .transaction-symbol .mini-wallet:after {
        content: "";
        position: absolute;
        left: 6px;
        bottom: 5px;
        width: 9px;
        height: 3px;
        border-radius: 3px;
        background: #FFFFFF;
    }

    /* Different icon for each promotional slide */
    .transaction-symbol .mini-chart {
        width: 32px;
        height: 29px;
        display: block;
        position: relative;
        border-bottom: 2px solid #8EDFFF;
        border-left: 2px solid #8EDFFF;
    }
    .transaction-symbol .mini-chart:before {
        content: "";
        position: absolute;
        left: 5px;
        bottom: 2px;
        width: 5px;
        height: 9px;
        border-radius: 2px 2px 0 0;
        background: #38D7F2;
        box-shadow: 8px -7px 0 #6F9BFF, 16px -14px 0 #B18BFF;
    }
    .transaction-symbol .mini-insight {
        width: 29px;
        height: 29px;
        display: block;
        position: relative;
        border: 2px solid #8EAEFF;
        border-radius: 50%;
        background: radial-gradient(circle, #36D6F5 0 3px, transparent 4px);
    }
    .transaction-symbol .mini-insight:before,
    .transaction-symbol .mini-insight:after {
        content: "";
        position: absolute;
        background: #A5C7FF;
        border-radius: 2px;
    }
    .transaction-symbol .mini-insight:before {
        width: 2px;
        height: 9px;
        left: 12px;
        top: -7px;
    }
    .transaction-symbol .mini-insight:after {
        width: 9px;
        height: 2px;
        right: -7px;
        top: 12px;
    }

    .transaction-name {
        font-size: 14px;
        font-weight: 700;
    }

    .transaction-type {
        color: #9AA4B8;
        font-size: 11px;
        margin-top: 4px;
    }

    .transaction-status {
        color: #239A77;
        background: #E4F7EF;
        padding: 7px 13px;
        border-radius: 15px;
        font-size: 11px;
        font-weight: 700;
    }

    .promo-quote {
        color: white;
        font-size: 29px;
        font-weight: 800;
        line-height: 1.4;
        margin-bottom: 20px;
    }

    .promo-description {
        color: #F0EFFF;
        font-size: 13px;
        line-height: 1.8;
        max-width: 370px;
        margin: auto;
    }

    .signup-note {
        text-align: center;
        color: #AEBBD2;
        font-size: 12px;
        margin-top: 22px;
    }

    .signup-note span {
        color: #A88AFF;
        font-weight: 700;
    }

    @media (max-width: 750px) {
        .block-container {
            padding: 1rem;
        }

        .st-key-auth-left,
        .st-key-auth-right {
            border-radius: 18px;
            min-height: auto;
            padding: 25px;
        }

        .login-brand {
            margin-bottom: 30px;
        }

        .promo-panel {
            padding: 35px 10px;
        }
    }

    </style>
    """)

    left, right = st.columns([1, 1], gap="small")

    # LEFT LOGIN PANEL
    with left:

        with st.container(key="auth-left"):

            render_html("""
            <div class="login-brand" style="display:flex;align-items:center;gap:12px;">
                <svg width="46" height="46" viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg" aria-label="PayTrack logo">
                    <defs><linearGradient id="ptLoginGradient" x1="0" y1="0" x2="1" y2="1"><stop offset="0%" stop-color="#35D6F5"/><stop offset="100%" stop-color="#7966FF"/></linearGradient></defs>
                    <rect x="5" y="5" width="90" height="90" rx="24" fill="#202D50" stroke="#5267A5" stroke-width="2"/>
                    <rect x="19" y="25" width="62" height="48" rx="9" fill="url(#ptLoginGradient)"/>
                    <path d="M19 40H81" stroke="#FFFFFF" stroke-width="7"/>
                    <rect x="28" y="54" width="18" height="7" rx="3" fill="#FFFFFF"/>
                    <path d="M56 61L65 52L72 57L82 44" fill="none" stroke="#FFFFFF" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>
                </svg>
                <span>PayTrack</span>
            </div>

            <div class="login-heading">
                Welcome back
            </div>

            <div class="login-subtitle">
                Welcome back! Please enter your details.
            </div>

            <div class="login-divider">
                OR CONTINUE WITH YOUR ACCOUNT
            </div>
            """)

            # Social sign-in controls. Google uses Streamlit's OIDC login
            # when its credentials are configured in .streamlit/secrets.toml.
            social_google, social_apple, social_facebook = st.columns(3, gap="small")

            with social_google:
                if st.button("G", key="social_google", use_container_width=True,
                             help="Continue with Google"):
                    # Start Google OAuth only when credentials are configured.
                    # Otherwise keep the interface clean without showing a warning.
                    try:
                        google_config = st.secrets.get("auth", {}).get("google", {})
                        if google_config.get("client_id") and google_config.get("client_secret"):
                            st.login("google")
                    except Exception:
                        pass

            with social_apple:
                st.button(" ", key="social_apple", use_container_width=True,
                          help="Apple sign-in")

            with social_facebook:
                st.button("f", key="social_facebook", use_container_width=True,
                          help="Facebook sign-in")

            login_tab, register_tab = st.tabs(
                ["Login", "Create Account"]
            )

            # LOGIN
            with login_tab:

                with st.form("paytrack_login_form"):

                    username = st.text_input(
                        "Username",
                        placeholder="Enter your username"
                    )

                    password = st.text_input(
                        "Password",
                        type="password",
                        placeholder="Enter your password"
                    )

                    st.checkbox("Remember me")

                    submitted = st.form_submit_button(
                        "Log in",
                        use_container_width=True
                    )

                    if submitted:

                        if not username or not password:
                            st.error(
                                "Please enter your username and password."
                            )

                        else:
                            success, result = authenticate_user(
                                username,
                                password
                            )

                            if success:

                                st.session_state.logged_in = True
                                st.session_state.user_id = result["user_id"]
                                st.session_state.username = result["username"]

                                st.rerun()

                            else:
                                st.error(result)

                render_html("""
                <div class="signup-note">
                    Don't have an account?
                    <span>Use the Create Account tab</span>
                </div>
                """)

            # REGISTRATION
            with register_tab:

                render_html("""
                <div class="login-heading">
                    Create Account
                </div>

                <div class="login-subtitle">
                    Start your smarter financial journey.
                </div>
                """)

                with st.form("paytrack_register_form"):

                    new_username = st.text_input(
                        "Username",
                        placeholder="Choose a username"
                    )

                    email = st.text_input(
                        "Email Address",
                        placeholder="Enter your email address"
                    )

                    new_password = st.text_input(
                        "Password",
                        type="password",
                        placeholder="Create a password"
                    )

                    confirm_password = st.text_input(
                        "Confirm Password",
                        type="password",
                        placeholder="Confirm your password"
                    )

                    register_clicked = st.form_submit_button(
                        "Create Account",
                        use_container_width=True
                    )

                    if register_clicked:

                        if not all([
                            new_username,
                            email,
                            new_password,
                            confirm_password
                        ]):
                            st.error("Please fill in all fields.")

                        elif new_password != confirm_password:
                            st.error("Passwords do not match.")

                        else:
                            success, message = create_account(
                                new_username,
                                email,
                                new_password
                            )

                            if success:
                                st.success(message)
                            else:
                                st.error(message)

    # RIGHT PROMOTIONAL PANEL WITH WORKING CAROUSEL
    with right:

        with st.container(key="auth-right"):

            promo_slides = [
                {
                    "title": "Smart spending<br>starts with better<br>financial insights.",
                    "description": "Manage your finances with ease. Track spending, discover insights, analyze payment behaviour and make smarter financial decisions. Your financial journey starts here!",
                    "card_title": "Payment Received",
                    "card_type": "Digital Payment",
                    "status": "Paid",
                    "symbol": "wallet",
                },
                {
                    "title": "Understand your<br>spending habits<br>with confidence.",
                    "description": "Explore category-wise expenses, compare payment methods and understand where your money goes with clear financial summaries.",
                    "card_title": "Spending Analyzed",
                    "card_type": "Monthly Overview",
                    "status": "Analyzed",
                    "symbol": "chart",
                },
                {
                    "title": "Make smarter<br>financial decisions<br>every day.",
                    "description": "Use intelligent transaction insights to identify unusual activity, understand patterns and plan your spending more effectively.",
                    "card_title": "Smart Insights",
                    "card_type": "Behaviour Analysis",
                    "status": "Ready",
                    "symbol": "insight",
                },
            ]

            if "auth_promo_slide" not in st.session_state:
                st.session_state.auth_promo_slide = 0

            slide_index = st.session_state.auth_promo_slide
            slide = promo_slides[slide_index]

            nav_left, nav_dot, nav_right = st.columns([1, 1, 1])
            with nav_left:
                if st.button("‹", key="promo_previous", help="Previous slide"):
                    st.session_state.auth_promo_slide = (
                        st.session_state.auth_promo_slide - 1
                    ) % len(promo_slides)
                    st.rerun()

            with nav_dot:
                st.markdown(
                    '<div class="promo-dots">'
                    + ''.join(
                        f'<span class="promo-dot {"active" if i == slide_index else ""}"></span>'
                        for i in range(len(promo_slides))
                    )
                    + '</div>',
                    unsafe_allow_html=True,
                )

            with nav_right:
                if st.button("›", key="promo_next", help="Next slide"):
                    st.session_state.auth_promo_slide = (
                        st.session_state.auth_promo_slide + 1
                    ) % len(promo_slides)
                    st.rerun()

            # CSS-drawn PayTrack wallet mark. This avoids inline SVG being
            # sanitized by Streamlit's HTML renderer.
            icon_class = {
                "wallet": "mini-wallet",
                "chart": "mini-chart",
                "insight": "mini-insight",
            }.get(slide.get("symbol", "wallet"), "mini-wallet")
            symbol_svg = f'<span class="{icon_class}" aria-label="{escape(slide["card_title"])} icon"></span>'

            render_html(f"""
            <div class="promo-panel">
                <div class="transaction-card">
                    <div class="transaction-left">
                        <div class="transaction-symbol">
                            {symbol_svg}
                        </div>
                        <div>
                            <div class="transaction-name">
                                {escape(slide["card_title"])}
                            </div>
                            <div class="transaction-type">
                                {escape(slide["card_type"])}
                            </div>
                        </div>
                    </div>
                    <div class="transaction-status">
                        {escape(slide["status"])}
                    </div>
                </div>

                <div class="promo-quote">
                    "{slide["title"]}"
                </div>

                <div class="promo-description">
                    {escape(slide["description"])}
                </div>
            </div>
            """)


# =========================================================
# MAIN DASHBOARD
# =========================================================

def main_dashboard():

    # PREMIUM BLACK + GOLD SIDEBAR THEME
    render_html("""
    <style>
    :root { color-scheme: dark; }

    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #080808 0%, #111111 100%) !important;
        border-right: 1px solid #8C6A25 !important;
    }
    [data-testid="stSidebar"] > div:first-child {
        background: transparent !important;
    }
    [data-testid="stSidebar"] [data-testid="stMarkdownContainer"],
    [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p,
    [data-testid="stSidebar"] h1,
    [data-testid="stSidebar"] h2,
    [data-testid="stSidebar"] h3 {
        color: #FFFFFF !important;
    }

    /* Button-based navigation: no radio circles or text-symbol icons */
    [data-testid="stSidebar"] [data-testid="stButton"] {
        margin-top: 8px !important;
        width: 100% !important;
    }
    [data-testid="stSidebar"] [data-testid="stButton"] button {
        display: flex !important;
        align-items: center !important;
        justify-content: flex-start !important;
        width: 100% !important;
        min-height: 52px !important;
        padding: 0 16px !important;
        margin: 0 0 9px 0 !important;
        background: #151515 !important;
        color: #F5F1E7 !important;
        border: 1px solid #51401F !important;
        border-radius: 12px !important;
        font-size: 14px !important;
        font-weight: 650 !important;
        text-align: left !important;
        box-shadow: none !important;
        transition: all .2s ease !important;
    }
    [data-testid="stSidebar"] [data-testid="stButton"] button:hover {
        background: #292114 !important;
        color: #FFFFFF !important;
        border-color: #D4AF37 !important;
    }
    [data-testid="stSidebar"] [data-testid="stButton"] button[kind="primary"] {
        background: linear-gradient(100deg, #3A2C12, #211B10) !important;
        color: #F5D77F !important;
        border: 1px solid #D4AF37 !important;
        box-shadow: 0 4px 14px rgba(212,175,55,.18) !important;
    }
    [data-testid="stSidebar"] [data-testid="stButton"] button p {
        color: inherit !important;
        font-size: 14px !important;
        font-weight: 650 !important;
    }
    [data-testid="stSidebar"] [data-testid="stButton"] button [data-testid="stIconMaterial"] {
        color: #D4AF37 !important;
        margin-right: 9px !important;
    }

    [data-testid="stSidebar"] [data-testid="stButton"] button {
        background: #17130B !important;
        color: #E8C875 !important;
        border: 1px solid #8C6A25 !important;
        border-radius: 10px !important;
        min-height: 43px !important;
        font-weight: 700 !important;
    }
    [data-testid="stSidebar"] [data-testid="stButton"] button:hover {
        background: #3A2C12 !important;
        border-color: #E8C875 !important;
        color: #FFFFFF !important;
    }
    [data-testid="stSidebar"] hr {
        border-color: #806020 !important;
    }
    </style>
    """)

    with st.sidebar:

        # BRAND LOGO
        st.markdown(
            """
            <div style="
                display:flex;
                align-items:center;
                gap:12px;
                padding:18px 8px 22px 8px;
                width:100%;
            ">
                <svg width="50" height="50" viewBox="0 0 100 100"
                     xmlns="http://www.w3.org/2000/svg"
                     style="flex-shrink:0;display:block;">
                    <defs>
                        <linearGradient id="paytrackSidebarLogoFinal"
                                        x1="0" y1="0" x2="1" y2="1">
                            <stop offset="0%" stop-color="#35D6F5"/>
                            <stop offset="100%" stop-color="#7966FF"/>
                        </linearGradient>
                    </defs>
                    <rect x="5" y="5" width="90" height="90" rx="24"
                          fill="#202D50" stroke="#5267A5" stroke-width="2"/>
                    <rect x="19" y="25" width="62" height="48" rx="9"
                          fill="url(#paytrackSidebarLogoFinal)"/>
                    <path d="M19 40H81" stroke="#FFFFFF" stroke-width="7"/>
                    <rect x="28" y="54" width="18" height="7" rx="3"
                          fill="#FFFFFF"/>
                    <path d="M56 61L65 52L72 57L82 44"
                          fill="none" stroke="#FFFFFF" stroke-width="4"
                          stroke-linecap="round" stroke-linejoin="round"/>
                </svg>
                <div style="min-width:0;">
                    <div style="
                        color:#FFFFFF;
                        font-size:27px;
                        font-weight:800;
                        line-height:1.15;
                        letter-spacing:-0.8px;
                    ">PayTrack</div>
                    <div style="
                        color:#FFFFFF;
                        opacity:0.88;
                        font-size:9px;
                        font-weight:600;
                        letter-spacing:1.4px;
                        margin-top:5px;
                    ">FINANCIAL ANALYTICS</div>
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

        st.divider()

        # ACCOUNT SECTION
        st.markdown("### ACCOUNT")

        render_html(f"""
        <div style="
            background:#1B2949;
            padding:15px;
            border-radius:12px;
            border:1px solid #34446C;
        ">

            <div style="
                color:#AAB8D8;
                font-size:10px;
                letter-spacing:1px;
            ">
                LOGGED IN AS
            </div>

            <div style="
                color:white;
                font-size:17px;
                font-weight:700;
                margin-top:7px;
            ">
                {escape(str(st.session_state.username or 'User'))}
            </div>

            <div style="
                color:#20D6A2;
                font-size:10px;
                margin-top:6px;
            ">
                ● ACCOUNT ACTIVE
            </div>

        </div>
        """)

        st.write("")
        st.divider()

        # NAVIGATION MENU
        st.markdown("### MAIN MENU")

        # Button navigation uses real Material icons and removes radio circles.
        if "paytrack_navigation" not in st.session_state:
            st.session_state.paytrack_navigation = "Dashboard"

        def select_paytrack_page(selected_page):
            st.session_state.paytrack_navigation = selected_page

        navigation_items = [
            ("Dashboard", ":material/dashboard:  Dashboard"),
            ("Transactions", ":material/swap_horiz:  Transactions"),
            ("Spending Analytics", ":material/analytics:  Spending Analytics"),
            ("ML Predictions", ":material/psychology:  ML Predictions"),
            ("Anomaly Detection", ":material/shield:  Anomaly Detection"),
            ("User Behaviour Analysis", ":material/insights:  User Behaviour Analysis"),
            ("Budget & Savings", ":material/account_balance_wallet:  Budget & Savings"),
            ("AI Financial Assistant", ":material/assistant:  AI Financial Assistant"),
            ("Reports & Export", ":material/download:  Reports & Export"),
            ("Settings & Profile", ":material/settings:  Settings & Profile"),
        ]

        for page_name, button_label in navigation_items:
            st.button(
                button_label,
                key=f"nav_{page_name.lower().replace(' ', '_')}",
                type="primary" if st.session_state.paytrack_navigation == page_name else "secondary",
                use_container_width=True,
                on_click=select_paytrack_page,
                args=(page_name,),
            )

        page = st.session_state.paytrack_navigation

        st.divider()

        # SIDEBAR FOOTER
        render_html("""
        <div style="
            text-align:center;
            padding:12px 5px;
            color:#8796B8;
            font-size:10px;
            letter-spacing:1px;
            line-height:1.8;
        ">
            PAYTRACK VERSION 1.0
            <br>
            DIGITAL PAYMENT BEHAVIOUR ANALYZER
        </div>
        """)

        st.write("")

        logout_clicked = st.button(
            "LOG OUT",
            use_container_width=True
        )

    # MAIN HEADER
    render_html("""
    <div style="
        background:linear-gradient(
            110deg,
            #172443,
            #252052
        );
        border:1px solid #34446C;
        border-radius:14px;
        padding:20px 25px;
        margin-bottom:25px;
    ">

        <div style="
            color:#FFFFFF;
            font-size:25px;
            font-weight:800;
        ">
            PayTrack Analytics
        </div>

        <div style="
            color:#AAB8D8;
            font-size:12px;
            margin-top:6px;
            letter-spacing:1px;
        ">
            DIGITAL PAYMENT BEHAVIOUR ANALYZER
        </div>

    </div>
    """)

    # LOGOUT
    if logout_clicked:
        st.session_state.logged_in = False
        st.session_state.user_id = None
        st.session_state.username = None
        st.session_state.pop("paytrack_navigation", None)
        st.rerun()

    # DASHBOARD PAGE ROUTING
    if page == "Dashboard":
        show_overview(st.session_state.user_id)

    elif page == "Transactions":
        show_transactions(st.session_state.user_id)

    elif page == "Spending Analytics":
        show_spending_analytics(st.session_state.user_id)

    elif page == "ML Predictions":
        show_ml_predictions(st.session_state.user_id)

    elif page == "Anomaly Detection":
        show_anomaly_detection(st.session_state.user_id)

    elif page == "User Behaviour Analysis":
        show_user_behaviour(st.session_state.user_id)

    elif page == "Budget & Savings":
        show_budget_savings(st.session_state.user_id)

    elif page == "AI Financial Assistant":
        show_ai_financial_assistant(st.session_state.user_id)

    elif page == "Reports & Export":
        show_reports_export(st.session_state.user_id)

    elif page == "Settings & Profile":
        show_settings_profile(st.session_state.user_id)




# =========================================================
# APPLICATION ENTRY POINT
# =========================================================

if st.session_state.logged_in:
    main_dashboard()

else:
    authentication_page()