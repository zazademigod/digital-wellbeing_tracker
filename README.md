# Digital Wellbeing Tracker

A machine learning powered backend architecture designed to intelligently monitor users screen time, analyze digital usage patterns, and deliver personalized, evidence-based interventions to measurably reduce screen addiction.

## Project Overview

Current digital wellbeing tools often offer passive monitoring with no AI-driven, personalized intervention. This project fills that gap by utilizing an adaptive, intelligent system that targets specific usage behaviors.

### Core Features
* **Data Generation Pipeline**: Automated generation of synthetic user usage logs.
* **K-Means Clustering**: Machine learning model that segments users into Low, Moderate, and High-risk usage categories dynamically.
* **Alert Engine**: Threshold-based logic layer that calculates intervention strategies (Nudge, Warning, Block) based on real-time screen time data.
* **REST API**: A FastAPI server that exposes the intervention logic, ready to be consumed by a cross-platform mobile frontend.

## Project Structure
* `/data` - Contains the synthetic datasets and clustered machine learning outputs.
* `/docs` - Contains the academic proposal and research framework.
* `/Scripts` - Contains the Python data pipelines, Scikit-learn clustering models, and the FastAPI server application.

## Tech Stack
* **Language**: Python
* **Data Science**: Pandas, Scikit-learn
* **API Framework**: FastAPI, Uvicorn
* **Upcoming Frontend**: React Native, Node.js (Planned)

## How to Run Locally

1. Clone this repository.
2. Install the required dependencies: `pip install pandas scikit-learn fastapi uvicorn pydantic`
3. Navigate to the `Scripts` directory and start the API server: `uvicorn api:app --reload`
4. Access the interactive API documentation at `http://127.0.0.1:8000/docs`