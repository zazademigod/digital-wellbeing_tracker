# Digital Wellbeing Tracker

A machine learning powered backend architecture designed to intelligently monitor users screen time, analyze digital usage patterns, and deliver personalized, evidence-based interventions to measurably reduce screen addiction.

## Project Overview

Current digital wellbeing tools often offer passive monitoring with no AI-driven, personalized intervention. This project fills that gap by utilizing an adaptive, intelligent system that targets specific usage behaviors.

### Core Features
* **Data Generation Pipeline**: Automated generation of synthetic user usage logs.
* **K-Means Clustering**: Machine learning model that segments users into Low, Moderate, and High-risk usage categories dynamically.
* **Alert Engine**: Threshold-based logic layer that calculates intervention strategies (Nudge, Warning, Block) based on real-time screen time data.
* **REST API**: A FastAPI server that exposes the intervention logic, ready to be consumed by a cross-platform mobile frontend.
* **SQLite Database Integration:** Transitioned from static CSV storage to a robust, indexed relational database for secure and efficient data querying.
* **Historical Data Retrieval:** Implemented parameterized GET endpoints to safely fetch user-specific intervention histories.

## Project Structure
* `/data` - Contains the synthetic datasets and clustered machine learning outputs.
* `/docs` - Contains the academic proposal and research framework.
* `/Scripts` - Contains the Python data pipelines, Scikit-learn clustering models, and the FastAPI server application.

## Tech Stack
* **Language**: Python
* **Data Science**: Pandas, Scikit-learn
* **API Framework**: FastAPI, Uvicorn
* **Database**: SQLite
* **Testing**: Pytest, HTTPX
* **Upcoming Frontend**: React Native, Node.js (Planned)

## How to Run Locally

1. Clone this repository.
2. Install the required dependencies: 
   `pip install -r requirements.txt`
3. Initialize the database and migrate the mock data:
   `cd Scripts`
   `python setup_db.py`
4. Start the FastAPI server: 
   `uvicorn main:app --reload` 
5. Access the interactive API documentation at `http://127.0.0.1:8000/docs`

## API Endpoints

### 1. Live Usage Evaluation (POST)
Evaluates live screen time data and returns an immediate intervention action based on ML risk thresholds.
* **Endpoint:** `/evaluate-usage`
* **Payload:** `{"category": "Social Media", "minutes": 150, "risk_label": "Moderate usage"}`
* **Response:** `{"status": "success", "action": "SEND NUDGE: Time to take a quick break from Social Media"}`

### 2. Fetch User History (GET)
Retrieves historical usage and intervention data for a specific user from the SQLite database.
* **Endpoint:** `/intervention/{user_id}`
* **Response:** Returns a JSON list of past interventions and risk levels for the queried user.