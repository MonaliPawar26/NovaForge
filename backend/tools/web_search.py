"""
Web search tool – fetches search results for ResearchAgent context.
Uses DuckDuckGo (free, no API key) via duckduckgo-search.
"""
from pathlib import Path

# Lazy import to avoid hard dependency; falls back to empty results if not installed
def search(query: str, max_results: int = 5) -> list[dict[str, str]]:
    """
    Perform web search and return results.
    Returns list of {title, snippet, url}.
    """
    try:
        from duckduckgo_search import DDGS
        with DDGS() as ddgs:
            results = list(ddgs.text(query, max_results=max_results))
        return [
            {"title": r.get("title", ""), "snippet": r.get("body", ""), "url": r.get("href", "")}
            for r in results
        ]
    except ImportError:
        return []
    except Exception:
        return []


def format_search_context(query: str, max_results: int = 5) -> str:
    """Run search and return formatted context string for prompts."""
    results = search(query, max_results)
    if not results:
        return ""
    parts = [f"Web search results for '{query}':\n"]
    for i, r in enumerate(results, 1):
        parts.append(f"{i}. {r.get('title', '')}\n{r.get('snippet', '')}\n")
    return "\n".join(parts)
