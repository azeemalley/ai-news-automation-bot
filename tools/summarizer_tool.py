from crewai.tools import tool

@tool("Summarizer Tool")
def summarizer_tool(snippet: str) -> str:
    """
    Summarize a news snippet into one clear, professional sentence
    using Crewai's capabilities (no external APIs required).
    """
    
    snippet = snippet.strip().replace("\n", " ")

    max_length = 300
    if len(snippet) > max_length:
        snippet = snippet[:max_length].rstrip() + "..."

    
    sentences = snippet.split(". ")
    if len(sentences) > 0:
        summary = sentences[0].strip()
        if len(summary.split()) > 20:
            summary = " ".join(summary.split()[:20]) + "..."
    else:
        summary = snippet

    # Ensure it ends with a period
    if not summary.endswith("."):
        summary += "."

    return summary
