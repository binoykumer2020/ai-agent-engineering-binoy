As we are planning to add a research tool so we need to import 

`pip install requests beautifulsoup4`

It is good engineering practice once we have any tool/ agent need to test first, as if the agent does not work we need to find out issue is with the LLM ( Model) or the agent loop - so tool is the capability added and need to test befoe connecting to the agent.

2 tools - search_web and read_webpage

`search_web` uses SerpApi's Google Search API. Create a SerpApi account and set
the `SERPAPI_API_KEY` environment variable in your terminal before running
`python test_tools.py` or `python test_agent.py`. Do not commit or share the key.
Searches are sent to SerpApi and may count against your plan's quota.

In Bash, enter the key without displaying it:

```bash
read -rs -p "SerpApi API key: " SERPAPI_API_KEY; echo
export SERPAPI_API_KEY
```

The variable is available only in the current terminal session.

The scripts also download result pages directly; individual websites can block
those requests even when the search succeeds.
