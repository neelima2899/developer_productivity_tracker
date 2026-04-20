# Developer Productivity Tracker

## 🚀 Live Demo
https://developer-tracker-neelima.streamlit.app/

A Streamlit-based dashboard that analyzes GitHub repository activity, commit trends, and coding patterns for a given GitHub user.

## Features
- Fetches public repositories using the GitHub API
- Displays total repositories, commits, and active coding days
- Shows top programming languages
- Visualizes commits by repository
- Displays last 30 days commit trend
- Highlights most productive day of the week
- Gives simple productivity feedback based on commit activity

## Tech Stack
- Python
- Streamlit
- Pandas
- Matplotlib
- GitHub REST API

## Project Structure
- `app.py` - Streamlit frontend
- `github_utils.py` - GitHub API helper functions
- `analytics.py` - Commit and repository analytics
- `requirements.txt` - Project dependencies

## Run Locally

1. Clone the repository
2. Navigate to the project folder
3. Create and activate a virtual environment
4. Install dependencies

```bash
pip install -r requirements.txt
streamlit run app.py
