import os
from crewai.tools import tool 

@tool("Summarizer Tool")
def summarizer_tool(snippet: str) -> str:
    """Summarize a news snippet into one clear sentence using OpenAI or Gemini."""
    llm = os.getenv("USE_LLM", "OPENAI").upper()
    
    if llm == "GEMINI":
        import google.generativeai as genai
        genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
        model = genai.GenerativeModel("models/gemini-2.5-flash")
        response = model.generate_content(
            f"Summarize this in one professional sentence:\n\n{snippet}"
        )
        return response.text.strip()
    else:
        from openai import OpenAI
        client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": f"Summarize this in one professional sentence:\n\n{snippet}"}],
            temperature=0.3,
            max_tokens=60
        )
        return response.choices[0].message.content.strip()
