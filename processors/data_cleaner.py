import json
import os
import logging
import re

from pathlib import Path

logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")

# Use project root relative paths
PROJECT_ROOT = Path(__file__).parent.parent.resolve()
RAW_DIR = PROJECT_ROOT / "data" / "raw"
PROCESSED_DIR = PROJECT_ROOT / "data" / "processed"
PROCESSED_FILE = PROCESSED_DIR / "viral_dataset.json"

def load_raw_data(directory=RAW_DIR):
    all_data = []
    if not directory.exists():
        logging.error(f"Raw data directory does not exist: {directory}")
        return all_data

    for filename in os.listdir(directory):
        if filename.endswith(".json"):
            filepath = directory / filename
            try:
                with open(filepath, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    all_data.extend(data)
                logging.info(f"Successfully loaded data from {filename}")
            except json.JSONDecodeError as e:
                logging.error(f"Error decoding JSON from {filename}: {e}")
            except Exception as e:
                logging.error(f"Error loading data from {filename}: {e}")
    return all_data

def remove_duplicates(data):
    unique_data = []
    seen_urls = set()
    for item in data:
        url = item.get('url')
        if url and url not in seen_urls:
            unique_data.append(item)
            seen_urls.add(url)
        elif not url:
            identifier = (item.get('platform'), item.get('title_or_text'))
            if identifier not in seen_urls:
                unique_data.append(item)
                seen_urls.add(identifier)
            else:
                logging.info(f"Skipped duplicate (no URL, by title): {item.get('title_or_text')}")
        else:
            logging.info(f"Skipped duplicate (by URL): {url}")
    return unique_data

def normalize_text(text):
    if not isinstance(text, str):
        return ""
    text = text.lower()
    text = re.sub(r'[^a-z0-9\s]', '', text)
    text = re.sub(r'\s+', ' ', text).strip()
    return text

def filter_spam(data):
    spam_keywords = ["buy now", "free crypto", "giveaway", "earn money fast"]
    filtered_data = []
    for item in data:
        text = normalize_text(item.get('title_or_text', ''))
        if any(keyword in text for keyword in spam_keywords):
            logging.info(f"Filtered potential spam: {item.get('title_or_text')}")
            continue
        filtered_data.append(item)
    return filtered_data

def calculate_engagement_score(item):
    return item.get('engagement_score', 0)

def clean_and_process_data():
    logging.info("Starting data cleaning and processing...")
    raw_data = load_raw_data()
    logging.info(f"Loaded {len(raw_data)} raw entries.")

    deduplicated_data = remove_duplicates(raw_data)
    logging.info(f"After deduplication: {len(deduplicated_data)} entries.")

    spam_filtered_data = filter_spam(deduplicated_data)
    logging.info(f"After spam filtering: {len(spam_filtered_data)} entries.")

    processed_data = []
    for item in spam_filtered_data:
        item['title_or_text_normalized'] = normalize_text(item.get('title_or_text', ''))
        item['engagement_score'] = calculate_engagement_score(item)
        processed_data.append(item)

    os.makedirs(PROCESSED_DIR, exist_ok=True)
    with open(PROCESSED_FILE, 'w', encoding='utf-8') as f:
        json.dump(processed_data, f, ensure_ascii=False, indent=4)

    logging.info(f"Cleaned and processed data saved to {PROCESSED_FILE}")
    return PROCESSED_FILE

if __name__ == "__main__":
    clean_and_process_data()