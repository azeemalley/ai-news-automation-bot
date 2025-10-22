# main.py
from dotenv import load_dotenv
load_dotenv()

from crew.news_crew import NewsCrew

if __name__ == "__main__":
    print("🚀 Starting AI News Automation Bot...\n")
    
    topic = input("Enter the topic to fetch news about: ").strip()
    
    if not topic:
        topic = "AI"
    
    print(f"\n📰 Fetching news for topic: {topic}\n")
    
    try:
        result = NewsCrew(topic=topic).run()
        print("\n✅ Automation Complete!")
        print("🧾 Summary:\n", result)
    except Exception as e:
        print(f"❌ Error while running NewsCrew: {e}")
