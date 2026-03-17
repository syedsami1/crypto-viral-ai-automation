import json
import os
import logging
import requests
from dotenv import load_dotenv

# ------------------ Logging ------------------
logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")

# ------------------ Load Environment ------------------
load_dotenv()
OLLAMA_API_URL = os.getenv("OLLAMA_API_URL", "http://localhost:11434/api/generate")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "llama3")  # Default model

# ------------------ Load Processed Data ------------------
def load_processed_data(filepath="data/processed/viral_dataset.json"):
    """
    Load cleaned/processed data from JSON file.
    """
    try:
        with open(filepath, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        logging.error(f"Processed data file not found: {filepath}")
        return []
    except json.JSONDecodeError as e:
        logging.error(f"Error decoding JSON from {filepath}: {e}")
        return []

# ------------------ Prepare Prompt ------------------
def get_pattern_analysis_prompt(data_sample):
    """
    Create a prompt for the LLM based on a sample of processed data.
    """
    # Load prompt template from file
    try:
        with open("prompts/pattern_analysis.txt", "r", encoding="utf-8") as f:
            prompt_template = f.read()
    except FileNotFoundError:
        logging.warning("Pattern analysis prompt file not found. Using default prompt.")
        prompt_template = """Analyze the following viral crypto content data and extract key patterns.
Focus on: top viral hooks, common crypto narratives, trending topics, storytelling formats, and emotional triggers.
Provide structured insights.

Data Sample:
{data}

Structured Insights:"""

    # Limit data sample to first 10 items to avoid LLM context issues
    sample_texts = [item.get("title_or_text", "") for item in data_sample[:10]]
    data_str = json.dumps(sample_texts, ensure_ascii=False, indent=2)
    return prompt_template.format(data=data_str)

# ------------------ Pattern Analysis ------------------
def analyze_patterns():
    """
    Run pattern analysis using Ollama LLM and save results.
    """
    logging.info("Starting pattern analysis with Ollama...")
    processed_data = load_processed_data()

    if not processed_data:
        logging.warning("No processed data found for pattern analysis. Exiting.")
        return "No patterns analyzed due to lack of data."

    prompt = get_pattern_analysis_prompt(processed_data)

    headers = {"Content-Type": "application/json"}
    payload = {
        "model": OLLAMA_MODEL,
        "prompt": prompt,
        "stream": False  # non-streaming response
    }

    try:
        response = requests.post(OLLAMA_API_URL, headers=headers, data=json.dumps(payload), timeout=300)
        response.raise_for_status()
        result = response.json()

        # Ollama API response structure may vary; usually 'response' key has the text
        patterns = result.get("response", "No patterns extracted.")

        # Save output
        output_path = "output/viral_patterns.txt"
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(patterns)

        logging.info(f"Pattern analysis results saved to {output_path}")
        return patterns

    except requests.exceptions.ConnectionError as e:
        logging.error(f"Cannot connect to Ollama at {OLLAMA_API_URL}. Is it running? Error: {e}")
        return f"Error: Could not connect to Ollama. {e}"
    except requests.exceptions.Timeout:
        logging.error("Ollama API request timed out.")
        return "Error: Ollama API request timed out."
    except requests.exceptions.RequestException as e:
        logging.error(f"Error during Ollama API request: {e}")
        return f"Error: Ollama API request failed. {e}"
    except Exception as e:
        logging.error(f"Unexpected error during pattern analysis: {e}")
        return f"Error: Unexpected error occurred. {e}"

# ------------------ Run Script Directly ------------------
if __name__ == "__main__":
    # Ensure processed data exists and Ollama is running
    analysis_result = analyze_patterns()
    print(analysis_result)