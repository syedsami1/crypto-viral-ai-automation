import os
import sys
import logging
import json
from datetime import datetime

# Add the project root to the Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from collectors import youtube_collector, twitter_collector, reddit_collector, news_collector
from processors import data_cleaner
from agents import pattern_agent, idea_agent

# --- Logging Configuration ---
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# --- Helper Function to Save Raw Data ---
def save_raw_data(platform_name, data):
    """
    Save the raw collected data to JSON files in data/raw folder.
    """
    output_dir = "data/raw"
    os.makedirs(output_dir, exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filepath = os.path.join(output_dir, f"{platform_name}_viral_posts_{timestamp}.json")
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)
    logging.info(f"Saved raw {platform_name} data to {filepath}")

# --- Main Pipeline ---
def main():
    """
    Run the AI crypto content pipeline:
    Steps: collect | clean | analyze | generate | all
    """
    if len(sys.argv) < 2:
        logging.error("Usage: python run_pipeline.py [collect|clean|analyze|generate|all]")
        sys.exit(1)

    command = sys.argv[1].lower()

    # Step 1 — Collect Data
    if command == "collect" or command == "all":
        logging.info("--- Starting Data Collection ---")
        try:
            youtube_data = youtube_collector.collect_youtube_data()
            save_raw_data("youtube", youtube_data)

            twitter_data = twitter_collector.collect_twitter_data()
            save_raw_data("twitter", twitter_data)

            reddit_data = reddit_collector.collect_reddit_data()
            save_raw_data("reddit", reddit_data)

            news_data = news_collector.collect_news_data()
            save_raw_data("news", news_data)
        except Exception as e:
            logging.error(f"Error during data collection: {e}")
        logging.info("--- Data Collection Finished ---")

    # Step 2 — Clean Data
    if command == "clean" or command == "all":
        logging.info("--- Starting Content Cleaning ---")
        try:
            data_cleaner.clean_and_process_data()
        except Exception as e:
            logging.error(f"Error during data cleaning: {e}")
        logging.info("--- Content Cleaning Finished ---")

    # Step 3 — Pattern Analysis
    if command == "analyze" or command == "all":
        logging.info("--- Starting Pattern Analysis ---")
        try:
            pattern_agent.analyze_patterns()
        except Exception as e:
            logging.error(f"Error during pattern analysis: {e}")
        logging.info("--- Pattern Analysis Finished ---")

    # Step 4 — Idea Generation
    if command == "generate" or command == "all":
        logging.info("--- Starting Idea Generation ---")
        try:
            ideas = idea_agent.generate_content_ideas()
            if isinstance(ideas, dict):
                print(json.dumps({"output": ideas}, ensure_ascii=False, indent=4))  # Wrap in 'output' key for n8n
            else:
                print(json.dumps({"output": {"error": str(ideas)}}))
        except Exception as e:
            logging.error(f"Error during idea generation: {e}")
        logging.info("--- Idea Generation Finished ---")

    # Unknown Command
    if command not in ["collect", "clean", "analyze", "generate", "all"]:
        logging.error(f"Unknown command: {command}")
        sys.exit(1)

# --- Entry Point ---
if __name__ == "__main__":
    main()