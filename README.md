Title:
Carbon Credit Estimation System Using Machine Learning

Description:
This project is a machine learning-based system that estimates soil carbon storage and calculates potential carbon credit earnings for farmers.The system uses agricultural, environmental, and regional data to predict the Soil Organic Carbon (SOC) class for a given village. Based on this prediction and the land size provided by the farmer, it calculates the total carbon stored, converts it into carbon credits, and estimates the monetary value.The model is designed to simplify usage by requiring only minimal input from the farmer, making it suitable for real-world adoption through cooperatives or agricultural agencies.

Features:
Predicts Soil Organic Carbon (SOC) class using machine learning
Requires only Village ID and land size as input
Converts SOC class into estimated carbon storage (tons of CO₂)
Calculates carbon credits (1 credit = 1 ton CO₂)
Estimates farmer earnings in INR
Lightweight and fast prediction system
Suitable for integration with government or NGO platforms

Tech Stack:
Programming Language: Python
Libraries: pandas, scikit-learn, xgboost
Development Tool: Visual Studio Code
Machine Learning Algorithm: XGBoost Classifier
Dataset: Agricultural, soil, and environmental dataset (CSV format)

Input:
Village ID (e.g., VLG_072)
Land Holding Size (hectares)

Output:
Predicted SOC Class (Low / Medium / High)
Estimated Carbon Storage (tons of CO₂)
Carbon Credits Earned
Estimated Earnings (in INR)

Screenshots
<img width="907" height="526" alt="Screenshot 2026-04-13 151149" src="https://github.com/user-attachments/assets/3a647fb1-17e7-4ff6-a3e2-23931c1cff51" />
