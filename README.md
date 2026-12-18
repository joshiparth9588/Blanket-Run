🧣 Blanket Run

Spread Warmth, Share Hope ❤️

Blanket Run is an AWS-powered winter blanket donation platform that connects donors with people who need warmth during winter.

🎯 Problem Statement

Many people struggle to stay warm during winter due to a lack of blankets. Blanket Run provides a simple platform to record and manage blanket donations.

✨ Features

* Submit blanket donations.
* Store donation records in AWS S3.
* View total donors and total blankets.
* Search donations by city.
* View city-wise donation statistics.
* Refresh donation records.

🛠️ Technologies Used

* Python
* Streamlit
* AWS S3
* Boto3
* GitHub

☁️ AWS Services

Amazon S3: Stores donation records as JSON files.

🚀 How to Run

1. Clone this repository.
2. Install dependencies:

pip install -r requirements.txt

3. Configure AWS credentials securely using AWS CLI.
4. Run the application:

streamlit run app.py

🔐 Security

* S3 bucket access is private.
* AWS credentials should never be uploaded to GitHub.
* IAM permissions are used for controlled S3 access.

👨‍💻 Project

Blanket Run – AWS-powered winter blanket donation platform.

Built for Winter Hacks 2026.
