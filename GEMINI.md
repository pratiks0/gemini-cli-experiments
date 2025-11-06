# Gemini Project: AI Agents

This project contains two AI agents, each in its own directory: `search_agent` and `price_tracker_agent`.

## Project Overview

This project is a collection of two simple AI agents built with Python. Each agent is designed to perform a specific task and is contained in its own subdirectory.

### 1. Search Agent

*   **Directory:** `search_agent`
*   **Purpose:** This agent takes a search query from the user, performs a search on DuckDuckGo, and opens the first search result in a web browser.
*   **Key Files:**
    *   `website_search_agent.py`: The main script for the agent.
    *   `ai_files/website_search_agent.md`: Documentation for the script.
    *   `ai_files/ai_agent_overview.md`: A general overview of AI agents.

#### Running the Search Agent

1.  **Navigate to the `search_agent` directory:**
    ```bash
    cd search_agent
    ```
2.  **Install dependencies:**
    ```bash
    pip install duckduckgo-search
    ```
3.  **Run the script:**
    ```bash
    python website_search_agent.py
    ```

### 2. Price Tracker Agent

*   **Directory:** `price_tracker_agent`
*   **Purpose:** This agent tracks the price of a product on the `books.toscrape.com` website and sends an email notification if the price drops below a specified amount.
*   **Key Files:**
    *   `price_tracker_agent.py`: The main script for the agent.
    *   `ai_files/price_tracker_agent.md`: Documentation for the script.

#### Running the Price Tracker Agent

1.  **Navigate to the `price_tracker_agent` directory:**
    ```bash
    cd price_tracker_agent
    ```
2.  **Install dependencies:**
    ```bash
    pip install requests beautifulsoup4 schedule
    ```
3.  **Configure the script:**
    *   Open `price_tracker_agent.py` and set your `EMAIL_PASSWORD`.
4.  **Run the script:**
    ```bash
    python price_tracker_agent.py
    ```

## Development Conventions

*   Each agent is self-contained in its own directory.
*   Documentation for each agent is located in the `ai_files` subdirectory within the agent's directory.
