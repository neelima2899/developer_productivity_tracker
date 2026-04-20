from collections import Counter
from datetime import datetime

def summarize_repos(repos):
    language_counter = Counter()

    for repo in repos:
        lang = repo.get("language")
        if lang:
            language_counter[lang] += 1

    return {
        "total_repos": len(repos),
        "top_languages": language_counter.most_common(5)
    }

def summarize_commits(all_commits):
    commit_dates = []
    weekday_counter = Counter()

    for repo_name, commits in all_commits.items():
        for commit in commits:
            try:
                date_str = commit["commit"]["author"]["date"]
                date_obj = datetime.strptime(date_str, "%Y-%m-%dT%H:%M:%SZ")
                commit_dates.append(date_obj.date())
                weekday_counter[date_obj.strftime("%A")] += 1
            except (KeyError, TypeError, ValueError):
                continue

    unique_days = len(set(commit_dates))
    total_commits = len(commit_dates)

    most_productive_day = None
    if weekday_counter:
        most_productive_day = weekday_counter.most_common(1)[0][0]

    return {
        "total_commits": total_commits,
        "active_days": unique_days,
        "most_productive_day": most_productive_day
    }

def get_daily_commit_trend(all_commits):
    from collections import Counter
    from datetime import datetime, timedelta

    today = datetime.today().date()
    last_30_days = [today - timedelta(days=i) for i in range(30)]

    date_counter = Counter()

    for commits in all_commits.values():
        for commit in commits:
            try:
                date_str = commit["commit"]["author"]["date"]
                date_obj = datetime.strptime(date_str, "%Y-%m-%dT%H:%M:%SZ").date()
                if date_obj in last_30_days:
                    date_counter[date_obj] += 1
            except:
                continue

    trend_data = []
    for day in reversed(last_30_days):
        trend_data.append({
            "date": day,
            "commits": date_counter[day]
        })

    return trend_data