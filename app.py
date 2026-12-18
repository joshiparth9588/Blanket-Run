import streamlit as st

st.set_page_config(
    page_title="Blanket Run",
    page_icon="🧣",
    layout="wide"
)

# Store donation records
if "donations" not in st.session_state:
    st.session_state.donations = []

# Website heading
st.title("🧣 Blanket Run")
st.subheader("Spread Warmth, Share Hope ❤️")

st.write(
    "A platform to connect blanket donors "
    "with people who need warmth during winter."
)

st.divider()

# Donation form
st.header("Donate a Blanket")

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

    # Button must stay inside the form
    submitted = st.form_submit_button("Submit Donation")

# Process submitted donation
if submitted:

    if name.strip() and city.strip() and contact.strip():

        donation = {
            "Donor Name": name,
            "City": city,
            "Blankets": quantity,
            "Contact": contact
        }

        st.session_state.donations.append(donation)

        st.success("Donation submitted successfully!")

    else:
        st.error("Please fill all the details.")

st.divider()

# Donor Dashboard
st.header("📊 Donor Dashboard")

total_donors = len(st.session_state.donations)

total_blankets = sum(
    item["Blankets"]
    for item in st.session_state.donations
)

col1, col2 = st.columns(2)

with col1:
    st.metric("Total Donors", total_donors)

with col2:
    st.metric("Total Blankets", total_blankets)

if st.session_state.donations:

    st.subheader("Donation Records")

    st.dataframe(
        st.session_state.donations,
        use_container_width=True
    )

else:
    st.info("No donations received yet.")

#Blanket Run - AWS S3 Project