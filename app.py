import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

from github_utils import get_repos, get_repo_commits
from analytics import summarize_repos, summarize_commits
from analytics import get_daily_commit_trend

st.set_page_config(page_title="Developer Productivity Tracker", layout="wide")

st.title("Developer Productivity Tracker")
st.write("Analyze GitHub repositories, commit activity, and coding patterns.")

username = st.text_input("Enter your GitHub username")

if username:
    repos = get_repos(username)

    if not repos:
        st.error("No repositories found or invalid GitHub username.")
    else:
        repo_summary = summarize_repos(repos)

        all_commits = {}
        repo_commit_counts = []

        for repo in repos[:10]:
            repo_name = repo["name"]
            commits = get_repo_commits(username, repo_name)
            all_commits[repo_name] = commits

            repo_commit_counts.append({
                "Repository": repo_name,
                "Commits": len(commits)
            })

        commit_summary = summarize_commits(all_commits)

        st.subheader("Overview")
        col1, col2, col3 = st.columns(3)

        col1.metric("Total Repositories", repo_summary["total_repos"])
        col2.metric("Total Commits", commit_summary["total_commits"])
        col3.metric("Active Coding Days", commit_summary["active_days"])

        if commit_summary["most_productive_day"]:
            st.info(f"Most productive day: {commit_summary['most_productive_day']}")

        st.subheader("Top Languages")
        lang_df = pd.DataFrame(repo_summary["top_languages"], columns=["Language", "Count"])
        st.dataframe(lang_df, use_container_width=True)

        st.subheader("Commits by Repository")
        commits_df = pd.DataFrame(repo_commit_counts)

        if not commits_df.empty:
            fig, ax = plt.subplots(figsize=(10, 5))
            ax.bar(commits_df["Repository"], commits_df["Commits"])
            ax.set_xlabel("Repository")
            ax.set_ylabel("Number of Commits")
            ax.set_title("Commit Count by Repository")
            plt.xticks(rotation=45, ha="right")
            st.pyplot(fig)

        st.subheader("Repository Commit Table")
        st.dataframe(commits_df, use_container_width=True)

        st.subheader("Last 30 Days Commit Trend")

        trend_data = get_daily_commit_trend(all_commits)
        trend_df = pd.DataFrame(trend_data)

        if not trend_df.empty:
            fig, ax = plt.subplots(figsize=(10, 4))
            ax.plot(trend_df["date"], trend_df["commits"], marker='o')
            ax.set_xlabel("Date")
            ax.set_ylabel("Commits")
            ax.set_title("Daily Commit Activity (Last 30 Days)")
            plt.xticks(rotation=45)
            st.pyplot(fig)

            if commit_summary["total_commits"] < 5:
                st.warning("Low activity detected. Try contributing more frequently.")
            else:
                st.success("Great consistency in coding activity!")


        
    