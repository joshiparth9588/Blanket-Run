# 🧣 Blanket Run – Spread Warmth, Share Hope ❤️

**Blanket Run** is an AWS-powered web application designed to connect blanket donors with people who need warmth during cold weather.

The platform allows users to donate blankets, track donations, search donation records by city, and view donation statistics through an interactive dashboard.

🌐 **Live Application:**  
[Open Blanket Run](https://joshiparth9588-blanket-run-app-oygpwt.streamlit.app/)

---

## 🎯 Project Overview

The main goal of Blanket Run is to make blanket donations simple, accessible, and transparent.

The application uses cloud technology to store donation records securely and provides an easy-to-use interface for managing and viewing donation information.

---

## ✨ Features

- 🏠 **Home Page:** Introduction to the Blanket Run platform.
- 🧣 **Online Donation Form:** Users can submit blanket donations.
- 📊 **Interactive Dashboard:** Displays donation statistics.
- 🔍 **City-wise Search:** Find donation records by city.
- 📈 **Donation Analytics:** View city-wise donation data and charts.
- ☁️ **AWS S3 Storage:** Stores donation records in the cloud.
- 🔐 **Privacy Protection:** Donor contact numbers are not displayed in public donation records.
- 📱 **User-Friendly Interface:** Simple and easy-to-use design.

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend Programming |
| Streamlit | Web Application |
| AWS S3 | Cloud Data Storage |
| Boto3 | AWS Integration |
| Pandas | Data Processing and Analytics |
| JSON | Donation Data Storage |
| Git & GitHub | Version Control |
| Streamlit Community Cloud | Application Deployment |

---

## ☁️ AWS Architecture

### Application Flow

```text
        User
          |
          v
   Streamlit Web App
          |
          v
      Python
          |
          v
       Boto3
          |
          v
      AWS S3
          |
          v
   Donation Data (JSON)
```

### AWS Services Used

**Amazon S3**
- Stores donation records in JSON format.
- Provides cloud-based data storage.
- Allows the application to retrieve and update donation information.

**Boto3**
- Connects the Python application with AWS services.
- Handles communication with Amazon S3.

**AWS Region:** `ap-south-1`

---

## 📸 Project Screenshots

### 1. Home Page

![Home Page](screenshots/01-home-page.png)

### 2. Home Page Details

![Home Page Details](screenshots/02-home-page-details.png)

### 3. Donation Form

![Donation Form](screenshots/03-donation-form.png)

### 4. Dashboard Overview

![Dashboard Overview](screenshots/04-dashboard-overview.png)

### 5. Dashboard Analytics

![Dashboard Analytics](screenshots/05-dashboard-analytics.png)

### 6. Find Donations

![Find Donations](screenshots/06-find-donations.png)

---

## 🚀 Run the Project Locally

Follow these steps to run Blanket Run on your computer.

### 1. Clone the Repository

```bash
git clone https://github.com/joshiparth9588/Blanket-Run.git
```

### 2. Open the Project Folder

```bash
cd Blanket-Run
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure AWS Credentials

Configure your AWS credentials securely using the AWS credentials chain or environment variables.

For Streamlit Cloud deployment, configure the required AWS credentials through Streamlit Secrets.

**Never upload AWS access keys or secret keys to GitHub.**

### 5. Run the Application

```bash
streamlit run app.py
```

The application will open in your browser.

---

## 🎯 Project Objectives

- Encourage people to donate blankets.
- Connect donors with people who need warmth.
- Make donation management easier.
- Provide transparent donation statistics.
- Use cloud technology for storing donation records.
- Support community welfare through technology.

---

## 🔮 Future Enhancements

The project can be extended with additional features in the future:

- NGO Registration and Login.
- Volunteer Management System.
- Donation Pickup and Delivery Tracking.
- Location-based Donation Matching.
- Email and SMS Notifications.
- Advanced Analytics Dashboard.
- AI-based Donation Recommendations.

---

## 👨‍💻 Developer

**Parth Joshi**

B.Tech – Computer Science and Engineering

GitHub: [joshiparth9588](https://github.com/joshiparth9588)

Project Repository: [Blanket Run](https://github.com/joshiparth9588/Blanket-Run)

---

## ❤️ Our Mission

**Every blanket brings warmth and every donation brings hope.**

Let's use technology to make a difference and help people stay warm during cold weather.

**Spread Warmth. Share Hope. 🧣❤️**

## 🎥 Project Demo Videos

Watch the Blanket Run project demonstrations:

1. [Demo Video 1](https://youtu.be/04GSymEKgrI)
2. [Demo Video 2](https://youtu.be/xAKmOiBX64Y)


## 📊 Project Presentation

Explore the complete Blanket Run project overview, including its problem statement, solution, key features, technology stack, target users, and future scope.

📥 **[Download Project Presentation (PPT)](./Blanket_Run_Project_Overview.pptx)**
