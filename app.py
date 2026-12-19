import streamlit as st
import boto3
import json
import uuid
import pandas as pd
import re

from datetime import datetime
from botocore.exceptions import ClientError


# =====================================
# PAGE CONFIGURATION
# =====================================

st.set_page_config(
    page_title="Blanket Run | Spread Warmth",
    page_icon="🧣",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =====================================
# AWS CONFIGURATION
# =====================================

BUCKET_NAME = "blanket-run-parth-2026-01"
REGION = "ap-south-1"

# Streamlit Cloud credentials are stored in App Secrets.
# Locally, boto3 uses the normal AWS credential chain.

try:
    aws_access_key_id = st.secrets["AWS_ACCESS_KEY_ID"]
    aws_secret_access_key = st.secrets["AWS_SECRET_ACCESS_KEY"]
    aws_region = st.secrets.get("AWS_DEFAULT_REGION", REGION)

    s3 = boto3.client(
        "s3",
        region_name=aws_region,
        aws_access_key_id=aws_access_key_id,
        aws_secret_access_key=aws_secret_access_key
    )

except (KeyError, FileNotFoundError):

    s3 = boto3.client(
        "s3",
        region_name=REGION
    )


# =====================================
# WINTER THEME DESIGN
# =====================================

st.markdown("""
<style>

/* Main background */
.stApp {
    background-color: #EAF4FB;
    color: #17324D;
}

/* Main content text */
.stApp p,
.stApp label {
    color: #17324D;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #102D49;
}

[data-testid="stSidebar"] * {
    color: white !important;
}

/* Headings */
h1, h2, h3, h4 {
    color: #123B60 !important;
}

/* Hero section */
.main-title {
    background: linear-gradient(120deg, #102D49, #2675A8);
    padding: 35px;
    border-radius: 18px;
    margin-bottom: 25px;
}

.main-title h1 {
    color: white !important;
    font-size: 42px;
}

.main-title p {
    color: #FFFFFF !important;
    font-size: 17px;
}

/* Text input boxes */
.stTextInput input,
.stNumberInput input,
.stTextArea textarea {
    background-color: #FFFFFF !important;
    color: #102D49 !important;
    border: 2px solid #8CB9D8 !important;
    border-radius: 8px !important;
}

/* Placeholder text */
.stTextInput input::placeholder,
.stTextArea textarea::placeholder {
    color: #647C91 !important;
    opacity: 1 !important;
}

/* Input labels */
.stTextInput label,
.stNumberInput label,
.stSelectbox label {
    color: #123B60 !important;
    font-weight: bold !important;
}

/* Number input buttons */
.stNumberInput button {
    background-color: #DCECF8 !important;
    color: #102D49 !important;
}

/* Selectbox */
.stSelectbox div[data-baseweb="select"] {
    background-color: white !important;
    color: #102D49 !important;
}

/* Buttons */
.stButton > button,
.stFormSubmitButton > button {
    background-color: #176B9B !important;
    color: white !important;
    border-radius: 9px;
    border: none;
    font-weight: bold;
    padding: 10px;
}

.stButton > button:hover,
.stFormSubmitButton > button:hover {
    background-color: #102D49 !important;
    color: white !important;
}

/* Metrics */
[data-testid="stMetric"] {
    background-color: #FFFFFF;
    padding: 18px;
    border-radius: 12px;
    border: 1px solid #B8D5E8;
}

/* Alerts */
[data-testid="stAlert"] {
    border-radius: 10px;
}

/* Footer */
.footer {
    text-align: center;
    padding: 20px;
    color: #17324D;
}

</style>
""", unsafe_allow_html=True)


# =====================================
# AWS S3 LOAD DONATIONS
# =====================================

def load_donations():

    donations = []

    try:

        paginator = s3.get_paginator("list_objects_v2")

        for page in paginator.paginate(
            Bucket=BUCKET_NAME,
            Prefix="donations/"
        ):

            for obj in page.get("Contents", []):

                response = s3.get_object(
                    Bucket=BUCKET_NAME,
                    Key=obj["Key"]
                )

                donation = json.loads(
                    response["Body"].read().decode("utf-8")
                )

                donations.append(donation)

        return donations

    except (ClientError, json.JSONDecodeError) as e:

        st.error(f"Unable to load donations: {e}")
        return []


# =====================================
# SIDEBAR NAVIGATION
# =====================================

with st.sidebar:

    st.title("🧣 Blanket Run")

    st.caption("Spread Warmth, Share Hope ❤️")

    st.divider()

    page = st.radio(
        "Navigation",
        [
            "🏠 Home",
            "🎁 Donate Blankets",
            "📊 Dashboard",
            "🔍 Find Donations"
        ]
    )

    st.divider()

    st.info(
        "Every blanket brings warmth "
        "and every donation brings hope."
    )

    st.caption("Powered by AWS S3 ☁️")


# =====================================
# LOAD DONATIONS
# =====================================

donations = load_donations()


# =====================================
# HOME PAGE
# =====================================

if page == "🏠 Home":

    st.markdown(
        """
<div class="main-title">
<h1>🧣 Blanket Run</h1>
<p>Spread Warmth, Share Hope ❤️</p>
<p>Connecting blanket donors with people who need warmth during winter.</p>
</div>
        """,
        unsafe_allow_html=True
    )

    st.subheader("❄️ Welcome to Blanket Run")

    st.write(
        "Blanket Run is a donation platform designed "
        "to connect donors and communities. "
        "Our mission is to spread warmth during "
        "the cold winter season."
    )

    total_donors = len(donations)

    total_blankets = sum(
        int(item.get("Blankets", 0))
        for item in donations
    )

    total_cities = len(set(
        item.get("City", "").strip().casefold()
        for item in donations
        if item.get("City", "").strip()
    ))

    c1, c2, c3 = st.columns(3)

    with c1:
        st.metric("👥 Total Donors", total_donors)

    with c2:
        st.metric("🧣 Blankets Donated", total_blankets)

    with c3:
        st.metric("🏙️ Cities Reached", total_cities)

    st.divider()

    st.subheader("💙 Our Mission")

    col1, col2 = st.columns(2)

    with col1:
        st.info(
            "🎁 Donate blankets and help "
            "people stay warm."
        )

    with col2:
        st.info(
            "🤝 Discover donations available "
            "in different cities."
        )

    st.divider()

    st.subheader("❄️ How Blanket Run Works")

    step1, step2, step3 = st.columns(3)

    with step1:
        st.markdown("### 🎁 Donate")
        st.write("Register your blanket donation.")

    with step2:
        st.markdown("### 🤝 Connect")
        st.write("Connect with donation records in different cities.")

    with step3:
        st.markdown("### ❤️ Help")
        st.write("Spread warmth and support communities.")


# =====================================
# DONATION PAGE
# =====================================

elif page == "🎁 Donate Blankets":

    st.title("🎁 Donate a Blanket")

    st.write(
        "Your small contribution can make "
        "someone's winter warmer."
    )

    st.divider()

    with st.form("donation_form"):

        name = st.text_input(
            "Donor Name",
            placeholder="Enter your name"
        )

        city = st.text_input(
            "Your City",
            placeholder="Enter your city"
        )

        quantity = st.number_input(
            "Number of Blankets",
            min_value=1,
            max_value=1000,
            step=1
        )

        contact = st.text_input(
            "Contact Number",
            placeholder="Enter 10-digit mobile number",
            max_chars=10
        )

        submitted = st.form_submit_button(
            "❤️ Submit Donation",
            use_container_width=True
        )

    if submitted:

        if not name.strip() or not city.strip() or not contact.strip():

            st.error("Please fill all the details.")

        elif not re.fullmatch(r"[6-9][0-9]{9}", contact.strip()):

            st.error(
                "Please enter a valid 10-digit Indian mobile number."
            )

        else:

            donation = {
                "Donation ID": str(uuid.uuid4()),
                "Donor Name": name.strip(),
                "City": city.strip().title(),
                "Blankets": int(quantity),
                "Contact": contact.strip(),
                "Date": datetime.now().isoformat()
            }

            try:

                file_name = (
                    f"donations/{donation['Donation ID']}.json"
                )

                s3.put_object(
                    Bucket=BUCKET_NAME,
                    Key=file_name,
                    Body=json.dumps(donation).encode("utf-8"),
                    ContentType="application/json"
                )

                st.success(
                    "Donation saved successfully to AWS S3! ❤️"
                )

                st.balloons()

            except ClientError as e:

                st.error(f"AWS S3 Error: {e}")


# =====================================
# DASHBOARD PAGE
# =====================================

elif page == "📊 Dashboard":

    st.title("📊 Donation Dashboard")

    if st.button("🔄 Refresh Dashboard"):
        st.rerun()

    donations = load_donations()

    total_donors = len(donations)

    total_blankets = sum(
        int(item.get("Blankets", 0))
        for item in donations
    )

    total_cities = len(set(
        item.get("City", "").strip().casefold()
        for item in donations
        if item.get("City", "").strip()
    ))

    st.divider()

    c1, c2, c3 = st.columns(3)

    with c1:
        st.metric("👥 Total Donors", total_donors)

    with c2:
        st.metric("🧣 Total Blankets", total_blankets)

    with c3:
        st.metric("🏙️ Total Cities", total_cities)

    st.divider()

    st.subheader("📈 City-wise Donation Analytics")

    city_stats = {}

    for item in donations:

        city_name = item.get("City", "").strip().title()

        if not city_name:
            continue

        if city_name not in city_stats:

            city_stats[city_name] = {
                "Donors": 0,
                "Blankets": 0
            }

        city_stats[city_name]["Donors"] += 1

        city_stats[city_name]["Blankets"] += int(
            item.get("Blankets", 0)
        )

    if city_stats:

        stats_records = [
            {
                "City": city,
                "Total Donors": values["Donors"],
                "Total Blankets": values["Blankets"]
            }
            for city, values in city_stats.items()
        ]

        stats_records.sort(
            key=lambda x: x["Total Blankets"],
            reverse=True
        )

        st.dataframe(
            stats_records,
            use_container_width=True,
            hide_index=True
        )

        chart_data = pd.DataFrame(
            stats_records
        ).set_index("City")[["Total Blankets"]]

        st.subheader("🧣 Blankets Donated by City")

        st.bar_chart(chart_data)

        top_city = stats_records[0]

        st.success(
            f"🏆 Top Donating City: {top_city['City']} "
            f"({top_city['Total Blankets']} blankets)"
        )

    else:

        st.info("No donations available yet.")


# =====================================
# SEARCH DONATIONS PAGE
# =====================================

elif page == "🔍 Find Donations":

    st.title("🔍 Find Donations by City")

    st.write(
        "Search donation records by selecting a city."
    )

    cities = sorted(set(
        item.get("City", "").strip().title()
        for item in donations
        if item.get("City", "").strip()
    ))

    selected_city = st.selectbox(
        "Select City",
        ["All Cities"] + cities
    )

    if selected_city == "All Cities":

        filtered_donations = donations

    else:

        filtered_donations = [
            item for item in donations
            if item.get("City", "").strip().casefold()
            == selected_city.casefold()
        ]

    st.divider()

    st.write(
        f"Found {len(filtered_donations)} donation records."
    )

    if filtered_donations:

        public_records = [
            {
                "Donor Name": item.get("Donor Name", ""),
                "City": item.get("City", ""),
                "Blankets": item.get("Blankets", 0),
                "Date": item.get("Date", "")
            }
            for item in filtered_donations
        ]

        st.dataframe(
            public_records,
            use_container_width=True,
            hide_index=True
        )

    else:

        st.info("No donations found for this city.")


# =====================================
# FOOTER
# =====================================

st.divider()

st.markdown(
    """
<div class="footer">
<h4>🧣 Blanket Run</h4>
<p>Spread Warmth, Share Hope ❤️</p>
<p>Built with Python, Streamlit and AWS S3 ☁️</p>
</div>
    """,
    unsafe_allow_html=True
)