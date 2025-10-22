from crewai.tools import tool
import os
from slack_sdk import WebClient
from slack_sdk.errors import SlackApiError

@tool("Slack Bot Tool")
def slack_bot_tool(headline: str, summary: str, url: str) -> str:
    """Post summarized news updates to Slack in a clean format."""
    client = WebClient(token=os.getenv("SLACK_BOT_TOKEN"))
    channel_id = os.getenv("SLACK_CHANNEL_ID")

    message = f"📰 *{headline}*\n\n{summary}\n\n🔗 <{url}|Read more>"

    try:
        response = client.chat_postMessage(
            channel=channel_id,
            text=message,
            mrkdwn=True
        )
        if response["ok"]:
            return "✅ Successfully posted to Slack."
        else:
            return f"⚠️ Slack responded but not OK: {response}"
    except SlackApiError as e:
        return f"❌ Slack API Error: {e.response['error']}"
    except Exception as e:
        return f"❌ Unexpected error: {str(e)}"
