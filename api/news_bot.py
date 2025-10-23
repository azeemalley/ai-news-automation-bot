# api/news_bot.py
import json
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from crew.news_crew import NewsCrew

def handler(request):
    try:
        # Get topic from POST or GET
        topic = "Artificial Intelligence"

        if request.method == "POST":
            body = request.body.decode("utf-8") if hasattr(request, 'body') else ""
            if body:
                try:
                    data = json.loads(body)
                    topic = data.get("topic", "Artificial Intelligence")
                except json.JSONDecodeError:
                    from urllib.parse import parse_qs
                    parsed = parse_qs(body)
                    topic = parsed.get("topic", ["Artificial Intelligence"])[0]
        elif request.method == "GET":
            from urllib.parse import urlparse, parse_qs as url_parse_qs
            url = request.url if hasattr(request, 'url') else ""
            if url:
                query = urlparse(url).query
                if query:
                    params = url_parse_qs(query)
                    topic = params.get("topic", ["Artificial Intelligence"])[0]

        # Run the crew for the user-specified topic
        crew = NewsCrew(topic=topic)
        result = crew.run()

        return {
            "statusCode": 200,
            "headers": {"Content-Type": "application/json"},
            "body": json.dumps({
                "status": "success",
                "topic": topic,
                "result": str(result)
            })
        }

    except Exception as e:
        return {
            "statusCode": 500,
            "headers": {"Content-Type": "application/json"},
            "body": json.dumps({
                "status": "error",
                "message": str(e)
            })
        }

# Vercel entry point
def main(req):
    return handler(req)