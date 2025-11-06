import webbrowser
from duckduckgo_search import DDGS

def search_and_open(query):
    """Performs a DuckDuckGo search for the given query and opens the first result in a web browser."""
    try:
        # Get the first search result
        with DDGS() as ddgs:
            results = list(ddgs.text(query, max_results=1))
            if results:
                webbrowser.open(results[0]["href"])
            else:
                print("No search results found.")

    except Exception as e:
        print(f"An error occurred: {e}\n")

if __name__ == "__main__":
    # Get the search query from the user
    search_query = input("Enter your search query: ")

    # Search for the query and open the first result
    search_and_open(search_query)
