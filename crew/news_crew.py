# news_crew.py
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from crewai import Agent, Task, Crew
from tools.news_fetcher_tool import news_fetcher_tool
from tools.summarizer_tool import summarizer_tool
from tools.slack_bot_tool import slack_bot_tool
from tools.sheets_logger_tool import sheets_logger_tool


class NewsCrew:
    def __init__(self, topic="Artificial Intelligence"):
        self.topic = topic

    def run(self):
        # === AGENTS ===
        researcher = Agent(
            role="Senior News Researcher",
            goal=f"Find the latest breaking news about {self.topic}",
            backstory=(
                "You are a sharp, detail-oriented news analyst who scans global sources "
                "for high-impact, credible, and recent news articles."
            ),
            tools=[news_fetcher_tool],
            verbose=True
        )

        analyst = Agent(
            role="Intelligence Analyst",
            goal="Summarize complex news into one clear, professional sentence",
            backstory=(
                "You distill noisy information into precise, factual, and concise insights. "
                "You avoid fluff and focus on what truly matters."
            ),
            tools=[summarizer_tool],
            verbose=True
        )

        publisher = Agent(
            role="Team Communication Officer",
            goal="Deliver summarized news to Slack and log it reliably in Google Sheets",
            backstory=(
                "You ensure the team never misses critical updates. You are meticulous, "
                "reliable, and automate communication so humans can focus on decisions."
            ),
            tools=[slack_bot_tool, sheets_logger_tool],
            verbose=True
        )

        # === TASKS ===
        fetch_news = Task(
            description=(
                f"Fetch the 5 most relevant and recent news articles about '{self.topic}' "
                "using Google News. Return a list of articles, each with 'title', 'link', and 'snippet'."
            ),
            expected_output="A list of up to 5 news items in structured format",
            agent=researcher
        )

        summarize_news = Task(
            description=(
                "For each article from the previous step, generate a one-sentence summary "
                "that captures the core event or insight. Keep it professional and clear."
            ),
            expected_output="A list of one-sentence summaries matching the input articles",
            agent=analyst,
            context=[fetch_news] 
        )

        publish_news = Task(
            description=(
                "For each (title, summary, link) triplet from the prior steps:\n"
                "- Post a richly formatted message to Slack\n"
                "- Log the entry into Google Sheets with timestamp\n"
                "Ensure no duplicates and handle errors gracefully."
            ),
            expected_output="Confirmation that all items were posted to Slack and logged in Sheets",
            agent=publisher,
            context=[fetch_news, summarize_news] 
        )

        # === CREW ===
        crew = Crew(
            agents=[researcher, analyst, publisher],
            tasks=[fetch_news, summarize_news, publish_news],
            verbose=True
        )

        # === RUN ===
        result = crew.kickoff()
        return result
