
AI Product Recommendation System

A full-stack, data-driven recommendation engine that suggests computer and accessory products based on user behavior. This system uses collaborative filtering, product metadata, and quality-aware ranking to generate intelligent recommendations from real-world Amazon review data. It is deployed as a REST API using FastAPI and containerized with Docker.

This project demonstrates end-to-end machine learning engineering: large-scale data processing, model logic, API deployment, frontend integration, and containerized production packaging.



Project Overview

The AI Product Recommendation System is a machine learning–powered recommender built on over 3.4 million Amazon product reviews. It focuses specifically on the computers & accessories niche and generates both:
	•	Personalized recommendations based on similar user behavior
	•	Popular recommendations as a fallback when personalization is not possible

The system processes raw review data, filters it by product category using metadata, applies collaborative filtering techniques, and exposes recommendations through a FastAPI backend with a browser-based frontend.



Key Features
	•	Personalized Recommendations
Suggests products liked by users with similar behavior patterns.
	•	Popularity-Based Fallback
Displays top-rated and most-reviewed products when a user has no history.
	•	Quality-Aware Ranking
Filters out low-rated products and combines similarity with average rating.
	•	Niche Filtering (Computers & Accessories)
Uses metadata to restrict recommendations to relevant product categories.
	•	Human-Readable Output
Converts internal product IDs (ASINs) into real product names.
	•	Full-Stack Application
FastAPI backend, browser UI, and Dockerized deployment.
	•	Offline Evaluation Metrics
Includes Hit Rate@K, Precision@K, and Recall@K evaluation.



How It Works

1. Data Ingestion
	•	Loads Amazon Electronics reviews (3.4M+ rows).
	•	Loads product metadata (titles and categories).

2. Niche Filtering
	•	Extracts ASINs related to:
	•	laptops
	•	desktops
	•	monitors
	•	storage devices
	•	accessories
	•	Filters reviews to computer-related products only.

3. Collaborative Filtering
	•	Builds a user–item interaction graph.
	•	Finds similar users based on shared product interactions.
	•	Recommends items liked by similar users but not yet seen by the target user.

4. Quality-Aware Scoring

Final score formula:

final_score = (overlap_score × 0.7) + (average_rating × 0.3)

This ensures:
	•	Higher relevance (user similarity)
	•	Higher product quality (ratings)

5. Human-Readable Mapping
	•	Maps ASIN to product title using metadata.
	•	Outputs clean, real product names.

6. Backend API Layer
	•	Loads preprocessed recommendation artifacts at startup.
	•	Exposes a REST endpoint (/recommend) via FastAPI.
	•	Accepts a user ID and returns personalized recommendations.
	•	Falls back to popular items for cold-start users.



System Architecture

The system follows a production-style architecture:
	1.	Data Layer

	•	Raw Amazon reviews and metadata stored in compressed format.
	•	Preprocessed filtered datasets stored in data/processed.

	2.	ML Layer

	•	Collaborative filtering logic implemented in Python.
	•	User–item interaction mapping.
	•	Similarity scoring and quality-aware ranking.

	3.	Backend Layer (FastAPI)

	•	Loads precomputed recommendation artifacts at startup.
	•	Exposes a REST endpoint (/recommend).
	•	Handles cold-start fallback logic.

	4.	Frontend Layer

	•	Simple HTML + JavaScript UI.
	•	Accepts user ID input.
	•	Fetches recommendations from backend API.

	5.	Deployment Layer (Docker)

	•	Application packaged into a Docker container.
	•	Reproducible environment with all dependencies.
	•	Single-command startup for production-style execution.



Dataset

Source: Amazon Product Reviews (UCSD)
Category: Electronics
Time Range: 1996 – 2023

Files Used:
	•	Electronics_5.json.gz – Raw Amazon reviews
	•	meta_Electronics.json.gz – Product metadata
	•	computers_reviews.json – Filtered reviews dataset
	•	asin_to_title.json – ASIN to Title mapping

Note:
Due to GitHub file size limits, large dataset files are not included in the repository. Scripts are provided to regenerate all processed datasets from the original Amazon data.



Project Structure

product-recommender/

backend/
  app.py

frontend/
  index.html

data/
  raw/
    Electronics_5.json.gz
    meta_Electronics.json.gz
  processed/
    computers_reviews.json
    computers_asins.txt
    asin_to_title.json

ml/
  user_based_recommender.py
  filter_computers_asins.py
  filter_computers_reviews.py
  build_asin_title_map.py
  evaluate_recommender.py

Dockerfile
.dockerignore
requirements.txt
README.md




Installation
	1.	Clone the repository
	2.	Create a virtual environment (optional but recommended)
	3.	Install dependencies:

pip install -r requirements.txt




How to Run (Docker – Recommended)

docker build -t ai-product-recommender .
docker run -p 8000:8000 ai-product-recommender

Then open in browser:

http://127.0.0.1:8000/recommend




How to Run (Local)

python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
uvicorn backend.app:app --reload

Then open:

http://127.0.0.1:8000/recommend




API Endpoint

GET /recommend?user_id=<USER_ID>




Example User ID

A2OJRZGW5YVGNS




Example Output

StarTech USB 2.0 to SATA IDE Adapter
ASIN: B000VS4HDM | rating: 4.64 | reviews: 6798

SanDisk 2GB Class 4 SD Flash Memory Card
ASIN: B000BQ7GW8 | rating: 4.71 | reviews: 5984

TP-Link 5 Port Fast Ethernet Switch
ASIN: B000FNFSPY | rating: 4.70 | reviews: 4433




Evaluation Strategy
	•	Precision@K
	•	Recall@K
	•	Hit Rate@K
	•	Baseline vs Personalized comparison
	•	Cold-start analysis



Tech Stack

Languages
	•	Python
	•	JavaScript
	•	HTML/CSS

Backend
	•	FastAPI
	•	Uvicorn

Frontend
	•	Vanilla JavaScript
	•	HTML

ML Techniques
	•	Collaborative Filtering
	•	Popularity Ranking
	•	Quality-Aware Scoring

Data Processing
	•	Metadata Filtering
	•	Dataset Transformation

Deployment
	•	Docker



Future Enhancements
	•	Cloud deployment (AWS / GCP)
	•	Deep learning–based recommender models
	•	User authentication and profiles
	•	Product images and metadata enrichment
	•	Real-time recommendations



Author

Venkata Sricharan Reddy Rajula
AI and ML Enthusiast
Computer Science Engineering (AI and ML Specialization)



License

This project is for educational and portfolio purposes.



