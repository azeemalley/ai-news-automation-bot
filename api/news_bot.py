# api/news_bot.py
import json
import os
import sys

# Add project root to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from crew.news_crew import NewsCrew

def handler(request):
    try:
        # Run for your chosen topics
        topics = ["Artificial Intelligence", "Tech", "Crypto"]
        results = {}
        for topic in topics:
            crew = NewsCrew(topic=topic)
            result = crew.run()
            results[topic] = str(result)
        
        return {
            "statusCode": 200,
            "headers": {"Content-Type": "application/json"},
            "body": json.dumps({"status": "success", "results": results})
        }
    except Exception as e:
        return {
            "statusCode": 500,
            "headers": {"Content-Type": "application/json"},
            "body": json.dumps({"status": "error", "message": str(e)})
        }

# Vercel entry point
def main(req):
    return handler(req)