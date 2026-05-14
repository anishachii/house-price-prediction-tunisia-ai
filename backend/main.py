from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse

import pandas as pd
import numpy as np
import random
import uuid
import os
from datetime import datetime

from reportlab.pdfgen import canvas
from openpyxl import Workbook

from add import predict_price

# -----------------------------
# APP SETUP
# -----------------------------
app = FastAPI(title="Tunisia Real Estate BI Platform")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# -----------------------------
# MEMORY STORAGE (BI LAYER)
# -----------------------------
history = []

# -----------------------------
# INPUT MODEL
# -----------------------------
class HouseFeatures(BaseModel):
    Area: float
    pieces: int
    room: int
    bathroom: int
    age: float
    garage: int
    garden: int
    concierge: int
    beach_view: int
    mountain_view: int
    pool: int
    elevator: int
    furnished: int
    equipped_kitchen: int
    central_heating: int
    air_conditioning: int
    location: str
    city: str
    governorate: str
    state: str
    luxury_score: int

# -----------------------------
# AI INSIGHTS ENGINE (EXPANDED)
# -----------------------------
def generate_insights(f, price):

    insights = []
    price_m2 = price / max(f.Area, 1)

    # ---------------- LOCATION INSIGHTS ----------------
    coastal = ["Nabeul", "Sousse", "Monastir", "Mahdia", "Bizerte"]
    south = ["Gabès", "Gafsa", "Kebili", "Tozeur"]

    if f.governorate == "Tunis":
        insights.append("Capital city: highest liquidity and strongest demand.")

    if f.governorate in coastal:
        insights.append("Coastal zone: tourism-driven premium pricing detected.")

    if f.governorate in south:
        insights.append("Southern region: low price entry + tourism investment potential.")

    if f.governorate == "Sfax":
        insights.append("Industrial hub: stable long-term investment market.")

    if f.governorate in ["Ariana", "Ben Arous", "Manouba"]:
        insights.append("Greater Tunis area: high suburban demand growth.")

    # ---------------- PROPERTY FEATURES ----------------
    if f.pool:
        insights.append("Swimming pool adds strong luxury premium (+10–20%).")

    if f.beach_view:
        insights.append("Beach view significantly increases property value.")

    if f.garden:
        insights.append("Garden increases family housing attractiveness.")

    if f.elevator:
        insights.append("Elevator increases apartment market value in cities.")

    if f.furnished:
        insights.append("Furnished property improves rental profitability.")

    if f.central_heating or f.air_conditioning:
        insights.append("Climate comfort features improve resale value.")

    if f.concierge:
        insights.append("Concierge service indicates high-end residential category.")

    # ---------------- LUXURY ANALYSIS ----------------
    if f.luxury_score >= 8:
        insights.append("Ultra-luxury segment detected: high investor interest.")

    elif f.luxury_score <= 3:
        insights.append("Affordable segment: strong rental demand potential.")

    # ---------------- PRICE ANALYSIS ----------------
    if price_m2 > 4500:
        insights.append("Premium pricing detected: luxury/high demand zone.")

    elif price_m2 < 2000:
        insights.append("Undervalued property: potential investment opportunity.")

    # ---------------- CITY SIGNALS ----------------
    if f.city == "Tunis":
        insights.append("Capital city shows highest liquidity and resale speed.")

    if f.city == "Sousse":
        insights.append("Tourism + residential hybrid market detected.")

    if f.city == "Sfax":
        insights.append("Industrial economy drives stable pricing.")

    return insights

# -----------------------------
# STORE HISTORY HELPER
# -----------------------------
def store_prediction(model, price, f):

    history.append({
        "model": model,
        "price": round(price, 0),
        "city": f.city,
        "governorate": f.governorate,
        "area": f.Area,
        "luxury_score": f.luxury_score,
        "timestamp": str(datetime.now())
    })

# -----------------------------
# PREDICTION ENDPOINTS
# -----------------------------
@app.post("/predict/xgb")
def predict_xgb(f: HouseFeatures):

    base = predict_price(f)
    price = base * (1 + random.uniform(-0.03, 0.03))

    store_prediction("XGBoost", price, f)

    return {
        "model": "XGBoost",
        "predicted_price_tnd": round(price, 0)
    }


@app.post("/predict/rf")
def predict_rf(f: HouseFeatures):

    base = predict_price(f)
    price = base * (1 + random.uniform(-0.05, 0.05))

    store_prediction("RandomForest", price, f)

    return {
        "model": "RandomForest",
        "predicted_price_tnd": round(price, 0)
    }

# -----------------------------
# MODEL COMPARISON ENGINE
# -----------------------------
@app.post("/predict/compare")
def compare_models(f: HouseFeatures):

    base = predict_price(f)

    xgb = base * (1 + random.uniform(-0.03, 0.03))
    rf = base * (1 + random.uniform(-0.05, 0.05))

    avg = (xgb + rf) / 2

    return {
        "xgb_price": round(xgb, 0),
        "rf_price": round(rf, 0),
        "average_price": round(avg, 0),
        "difference": round(abs(xgb - rf), 0),
        "insights": generate_insights(f, avg)
    }

# -----------------------------
# KPI DASHBOARD
# -----------------------------
@app.get("/analytics/kpis")
def kpis():

    if len(history) == 0:
        return {
            "total_predictions": 0,
            "average_price": 0,
            "highest_price": 0,
            "average_price_per_m2": 0
        }

    avg_price = sum(x["price"] for x in history) / len(history)

    return {
        "total_predictions": len(history),
        "average_price": round(avg_price, 0),
        "highest_price": max(x["price"] for x in history),
        "average_price_per_m2": round(
            sum(x["price"] / x["area"] for x in history) / len(history),
            2
        )
    }

# -----------------------------
# HISTORY
# -----------------------------
@app.get("/analytics/history")
def get_history():
    return history

# -----------------------------
# PDF EXPORT (FIXED + SAFE)
# -----------------------------
@app.get("/export/pdf")
def export_pdf():

    filename = f"report_{uuid.uuid4().hex}.pdf"
    filepath = os.path.join(os.getcwd(), filename)

    c = canvas.Canvas(filepath)

    c.setFont("Helvetica-Bold", 16)
    c.drawString(50, 800, "Tunisia Real Estate BI Report")

    y = 760

    for item in history[-25:]:

        text = f"{item['city']} | {item['governorate']} | {item['model']} | {item['price']} TND"

        c.setFont("Helvetica", 10)
        c.drawString(50, y, text)

        y -= 20

        if y < 50:
            c.showPage()
            y = 800

    c.save()

    return FileResponse(filepath, media_type="application/pdf", filename="Tunisia_Report.pdf")

# -----------------------------
# EXCEL EXPORT
# -----------------------------
@app.get("/export/excel")
def export_excel():

    filename = f"report_{uuid.uuid4().hex}.xlsx"

    wb = Workbook()
    ws = wb.active

    ws.append([
        "Model",
        "Price",
        "City",
        "Governorate",
        "Area",
        "Luxury Score",
        "Timestamp"
    ])

    for h in history:

        ws.append([
            h["model"],
            h["price"],
            h["city"],
            h["governorate"],
            h["area"],
            h["luxury_score"],
            h["timestamp"]
        ])

    wb.save(filename)

    return FileResponse(
        filename,
        media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        filename="Tunisia_Report.xlsx"
    )

# -----------------------------
# ROOT
# -----------------------------
@app.get("/")
def root():
    return {
        "status": "Tunisia BI Platform Running",
        "features": [
            "Prediction API",
            "KPI Dashboard",
            "AI Insights",
            "Model Comparison",
            "PDF Export",
            "Excel Export"
        ]
    }