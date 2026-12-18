import streamlit as st
import boto3
import json
import uuid
from datetime import datetime
from botocore.exceptions import ClientError

st.set_page_config(
    page_title="Blanket Run",
    page_icon="🧣",
    layout="wide"
)

BUCKET_NAME = "blanket-run-parth-2026-01"
REGION = "ap-south-1"

s3 = boto3.client("s3", region_name=REGION)


# Load donations from AWS S3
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

    except ClientError as e:
        st.error(f"Unable to load donations: {e}")
        return []


# Header
st.title("🧣 Blanket Run")
st.subheader("Spread Warmth, Share Hope ❤️")

st.write(
    "A platform to connect blanket donors "
    "with people who need warmth during winter."
)

st.divider()


# Donation Form
st.header("🎁 Donate a Blanket")

with st.form("donation_form"):
    name = st.text_input("Donor Name")
    city = st.text_input("Your City")

    quantity = st.number_input(
        "Number of Blankets",
        min_value=1,
        max_value=1000,
        step=1
    )

    contact = st.text_input("Contact Number")

    submitted = st.form_submit_button("Submit Donation")

if submitted:
    if name.strip() and city.strip() and contact.strip():

        donation = {
            "Donation ID": str(uuid.uuid4()),
            "Donor Name": name.strip(),
            "City": city.strip(),
            "Blankets": int(quantity),
            "Contact": contact.strip(),
            "Date": datetime.now().isoformat()
        }

        try:
            file_name = f"donations/{donation['Donation ID']}.json"

            s3.put_object(
                Bucket=BUCKET_NAME,
                Key=file_name,
                Body=json.dumps(donation).encode("utf-8"),
                ContentType="application/json"
            )

            st.success("Donation saved successfully to AWS S3! ❤️")

        except ClientError as e:
            st.error(f"AWS S3 Error: {e}")

    else:
        st.error("Please fill all the details.")


st.divider()


# Donor Dashboard
st.header("📊 Donor Dashboard")

if st.button("🔄 Refresh Donation Records"):
    st.rerun()

donations = load_donations()

total_donors = len(donations)
total_blankets = sum(
    item["Blankets"] for item in donations
)

col1, col2 = st.columns(2)

with col1:
    st.metric("Total Donors", total_donors)

with col2:
    st.metric("Total Blankets", total_blankets)


# Search by City
st.divider()
st.header("🔍 Search Donations by City")

cities = sorted(set(
    item["City"].strip()
    for item in donations
    if item.get("City")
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
        if item["City"].strip().lower()
        == selected_city.lower()
    ]

st.write(f"Showing {len(filtered_donations)} donation records.")

# Public donation records - hide contact numbers
if filtered_donations:

    public_records = [
        {
            "Donor Name": item["Donor Name"],
            "City": item["City"],
            "Blankets": item["Blankets"],
            "Date": item["Date"]
        }
        for item in filtered_donations
    ]

    st.dataframe(
        public_records,
        use_container_width=True
    )

else:
    st.info("No donations found for this city.")


# City-wise statistics
st.divider()
st.header("🏙️ City-wise Donation Statistics")

if donations:

    city_stats = {}

    for item in donations:
        city_name = item["City"].strip()

        if city_name not in city_stats:
            city_stats[city_name] = {
                "Donors": 0,
                "Blankets": 0
            }

        city_stats[city_name]["Donors"] += 1
        city_stats[city_name]["Blankets"] += item["Blankets"]

    stats_records = [
        {
            "City": city,
            "Total Donors": values["Donors"],
            "Total Blankets": values["Blankets"]
        }
        for city, values in city_stats.items()
    ]

    st.dataframe(
        stats_records,
        use_container_width=True
    )

else:
    st.info("No city statistics available yet.")

    # Blanket Run - AWS S3 Donation Platform