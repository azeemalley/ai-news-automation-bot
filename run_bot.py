# run_bot.py
from crew.news_crew import NewsCrew

if __name__ == "__main__":
    print("🚀 Running AI News Bot...")
    topics = ["Artificial Intelligence", "Tech", "Crypto"]
    for topic in topics:
        NewsCrew(topic=topic).run()
    print("✅ Done!")