💰 Dynamic Pricing Engine

📌 Project Overview

Dynamic Pricing Engine is a Machine Learning based web application that recommends product prices based on demand, available stock, competitor price, and base price.

The system uses a Random Forest Regression model to generate recommended product prices.

🎯 Objectives

- Recommend suitable product prices.
- Analyze product demand and stock availability.
- Compare base price with recommended price.
- Maintain prediction history.
- Download price history as a CSV report.

⚙️ Technologies Used

- Python
- Streamlit
- Pandas
- NumPy
- Scikit-learn
- Joblib
- JSON

✨ Features

1. Interactive Dashboard
2. AI-Based Price Prediction
3. Product Price Comparison Chart
4. Price Prediction History
5. Permanent History Storage
6. CSV Report Download
7. Clear History Option

🖥️ Project Modules

- Dashboard: Displays prediction statistics and price comparison charts.
- Price Prediction: Generates recommended prices using product details.
- Price History: Stores and displays previous predictions.
- About: Provides project information.

🚀 How to Run the Project

Step 1: Install the required libraries.

pip install numpy pandas scikit-learn joblib streamlit

Step 2: Train the machine learning model.

python model.py

Step 3: Run the application.

streamlit run app.py

📂 Project Files

- "app.py" – Streamlit web application
- "model.py" – Machine Learning model training
- "pricing_model.pkl" – Saved trained model
- "price_history.json" – Stored prediction history

🤖 Machine Learning Algorithm

Random Forest Regression

The model is trained using synthetic sample data for educational demonstration.

📌 Conclusion

The Dynamic Pricing Engine demonstrates how Machine Learning can be used to generate product price recommendations through an interactive web application.

👩‍💻 Developed By

Antony Jenishipa

Computer Science and Engineering
