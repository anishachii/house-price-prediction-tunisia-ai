🏠 Tunisia Real Estate Intelligence Platform

An AI-powered full-stack system for predicting house prices in Tunisia and providing business intelligence insights using machine learning, geographic analysis, and interactive dashboards.

🚀 Overview

This project combines:

🤖 Machine Learning (XGBoost & Random Forest)
📊 Business Intelligence Dashboard
🗺️ Interactive Tunisia map visualization
🧠 AI-powered real estate insights engine
📈 Model comparison system

It helps users:

Predict property prices in Tunisia
Analyze real estate trends by region
Identify investment opportunities
Compare ML models performance visually
🎯 Features
🧠 AI & Machine Learning
House price prediction (TND)
Dual model system (XGBoost vs Random Forest)
AI-generated insights per property
Price per m² evaluation
Risk & investment classification
📊 Business Intelligence Dashboard
Interactive KPI-style dashboard
Model comparison bar chart
AI insights panel
Market segmentation (Luxury / Mid / Affordable)
🗺️ Geographic Intelligence (Tunisia)
Full Tunisia governorates coverage:
Tunis, Ariana, Ben Arous, Sfax, Sousse, Monastir, Nabeul, Bizerte, Mahdia, Kairouan, Gabès, Gafsa, Tozeur, Kebili, Tataouine, and more.
Interactive map selection
Region-based pricing intelligence
Smart colored markers (Green / Yellow / Red)
🧠 AI Insights Engine

The system automatically generates insights such as:

Market type classification
Investment opportunity detection
Luxury vs affordable property detection
Geographic demand analysis
Risk indicators (overpriced / undervalued)
Location-based intelligence (North / Coast / South Tunisia)
🛠️ Tech Stack
Backend
FastAPI
Scikit-learn
MLflow
Pandas / NumPy
Frontend
React.js
Material UI
Leaflet.js (Maps)
Recharts (Charts)
Axios

⚙️ Installation & Setup
1️⃣ Clone repository
git clone https://github.com/your-username/tunisia-real-estate-ai.git
cd tunisia-real-estate-ai
2️⃣ Backend setup
cd backend
pip install -r requirements.txt
uvicorn main:app --reload

Backend runs at:

http://127.0.0.1:8000
3️⃣ Frontend setup
cd frontend
npm install
npm start

Frontend runs at:

http://localhost:3000
📡 API Endpoints
Method	Endpoint	Description
POST	/predict/xgb	XGBoost prediction
POST	/predict/rf	Random Forest prediction
POST	/predict/compare	Model comparison
GET	/	Health check
🧠 AI Insights Examples

The system generates intelligent insights like:

🟢 Affordable market → low entry cost, high demand potential
🟡 Mid-range market → balanced investment opportunity
🔴 Luxury segment → high-value real estate
🏖 Coastal zone → tourism-driven price fluctuations
🏙 Capital region → high liquidity & fast resale
📈 Undervalued property → strong investment opportunity
⚠ Overpriced property → correction risk detected
🗺️ Tunisia Market Intelligence

The system analyzes:

North Tunisia (high value urban markets)
Coastal areas (tourism-driven economy)
South Tunisia (low cost, long-term investment)
Interior regions (emerging development zones)
📊 Dashboard Features
Interactive real estate map
Model comparison visualization
AI insights panel
Property prediction form
Market intelligence layer
📌 Project Goal

To simulate a real-world AI-powered real estate intelligence system combining:

Machine Learning
Geographic Data Analysis
Business Intelligence Dashboards
Decision Support Systems
👨‍💻 Author

Developed as a full-stack AI portfolio project demonstrating:

Machine Learning engineering
Data science workflow
Frontend BI dashboard design
API development (FastAPI)
Geographic analytics
📜 License

This project is licensed under the MIT License.

⭐ Future Improvements
Real-time property dataset integration
Advanced deep learning price prediction
Firebase user system
Live market scraping
Mobile application version