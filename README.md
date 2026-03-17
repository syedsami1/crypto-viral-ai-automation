# Crypto Viral AI Automation Pipeline

An automated system that collects viral crypto content, analyzes patterns using Ollama, and generates structured content ideas for creators.

**Live Demo**: https://cryptoviral-3w6g2snn.manus.space

## System Architecture

```
n8n Cron Trigger (Daily)
    ↓
Data Collection (YouTube, Twitter, Reddit, News)
    ↓
Content Cleaner (Deduplication, Normalization, Filtering)
    ↓
Pattern Analysis Agent (Ollama LLM)
    ↓
Idea Generation Agent (Ollama LLM)
    ↓
Output Formatter (JSON & Text)
    ↓
Save Results
```

![Architecture Diagram](https://private-us-east-1.manuscdn.com/sessionFile/eNPVALaK2mxIX00HYipvV8/sandbox/Vatn8lBttMSYhiTl8p1uxZ-images_1773744766891_na1fn_L2hvbWUvdWJ1bnR1L2NyeXB0by12aXJhbC1haS1hdXRvbWF0aW9uL2FyY2hpdGVjdHVyZQ.png?Policy=eyJTdGF0ZW1lbnQiOlt7IlJlc291cmNlIjoiaHR0cHM6Ly9wcml2YXRlLXVzLWVhc3QtMS5tYW51c2Nkbi5jb20vc2Vzc2lvbkZpbGUvZU5QVkFMYUsybXhJWDAwSFlpcHZWOC9zYW5kYm94L1ZhdG44bEJ0dE1TWWhpVGw4cDF1eFotaW1hZ2VzXzE3NzM3NDQ3NjY4OTFfbmExZm5fTDJodmJXVXZkV0oxYm5SMUwyTnllWEIwYnkxMmFYSmhiQzFoYVMxaGRYUnZiV0YwYVc5dUwyRnlZMmhwZEdWamRIVnlaUS5wbmciLCJDb25kaXRpb24iOnsiRGF0ZUxlc3NUaGFuIjp7IkFXUzpFcG9jaFRpbWUiOjE3OTg3NjE2MDB9fX1dfQ__&Key-Pair-Id=K2HSFNDJXOU9YS&Signature=nEEEQI9xXWamArJyDECcTK2R8cN5rT989GKTCgxI7d6xZjvwt8GrCVZJgodDDU7hv8pxFjGd5gFOgsv~DNesuzgFBvwcChi4scK5Ve3P-JEVAhrlUg9fulmNmvMd9qonnEwjqb7-tMDxcVrXv-javDkmSTzUxVFerYMoCVOAlNbL0GqJOfyI7lZC3LclyNNIJMSch5I0m4533iqxFOcqFD~PhenOjhkM8Yk7mVEDjAU~ppFggxXgIaI3MPNxVyOnDRQQ48H8Q2vxH4gS9cKy~xkxtBhHViDKQA5Zf46JoYAcIwI78UDnjb7PXjU0qycqcFPDrA5t~ShDW0STOMMUtw__)

## Directory Structure

```
crypto-viral-ai-automation/
├── agents/
│   ├── pattern_agent.py          # Analyzes viral patterns
│   └── idea_agent.py             # Generates content ideas
├── collectors/
│   ├── youtube_collector.py      # YouTube data collection
│   ├── twitter_collector.py      # Twitter/X data collection
│   ├── reddit_collector.py       # Reddit data collection
│   └── news_collector.py         # Crypto news collection
├── processors/
│   └── data_cleaner.py           # Data cleaning & processing
├── prompts/
│   ├── pattern_analysis.txt      # Pattern analysis prompt
│   └── idea_generation.txt       # Idea generation prompt
├── workflow/
│   └── n8n_crypto_automation.json # n8n workflow
├── data/
│   ├── raw/                      # Raw collected data
│   └── processed/                # Cleaned data
├── output/
│   ├── viral_patterns.txt        # Extracted patterns
│   └── content_ideas.json        # Generated ideas
├── run_pipeline.py               # Main pipeline orchestrator
├── requirements.txt              # Python dependencies
├── .env.example                  # Environment template
├── architecture.mmd              # Architecture diagram source
└── README.md                     # This file
```

## Tech Stack

- **Orchestration**: n8n
- **AI Engine**: Ollama (local LLM)
- **Language**: Python 3.x
- **Libraries**: requests, pandas, snscrape, praw, beautifulsoup4, python-dotenv
- **Containerization**: Docker compatible

## Setup Instructions

### 1. Install Ollama

Download from [ollama.com](https://ollama.com) and pull the model:

```bash
ollama pull llama3
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure Environment

```bash
cp .env.example .env
# Edit .env with your settings
```

### 4. Run the Pipeline

```bash
# Run all stages
python3 run_pipeline.py all

# Or run individual stages
python3 run_pipeline.py collect    # Data collection
python3 run_pipeline.py clean      # Content cleaning
python3 run_pipeline.py analyze    # Pattern analysis
python3 run_pipeline.py generate   # Idea generation
```

### 5. Import n8n Workflow

1. Open your n8n instance
2. Create new workflow → Import from File
3. Select `workflow/n8n_crypto_automation.json`
4. Configure paths and activate

## Output Flow

### Input: Raw Data Collection
- YouTube videos with views, likes, comments, shares
- Twitter posts with engagement metrics
- Reddit posts with upvotes and comments
- Crypto news articles with engagement scores

### Processing: Data Cleaning
- Remove duplicates
- Normalize text
- Filter spam
- Calculate engagement scores

### Analysis: Pattern Extraction
- Top viral hooks
- Common crypto narratives
- Trending topics
- Storytelling formats
- Emotional triggers

### Output: Generated Content Ideas

**Instagram Reels** (5 ideas)
- Hook, Topic, Storyline, Script Outline

**YouTube Videos** (3 ideas)
- Hook, Topic, Storyline, Script Outline

**Twitter Threads** (3 ideas)
- Hook, Topic, Storyline, Script Outline

### Example Output

```json
{
  "instagram_reels": [
    {
      "hook": "Unlock the secret to 100x gains!",
      "topic": "Hidden Altcoin Gems",
      "storyline": "Short, punchy video showcasing 3 altcoins with high growth potential",
      "script_outline": "Intro -> Reveal Coins -> CTA"
    }
  ],
  "youtube_videos": [
    {
      "hook": "The next Bitcoin Halving: What NO ONE is telling you!",
      "topic": "Bitcoin Halving Impact Analysis",
      "storyline": "In-depth analysis of historical halvings and market sentiment",
      "script_outline": "Intro -> Explain -> Data Review -> Conclusion"
    }
  ],
  "twitter_threads": [
    {
      "hook": "THREAD: 7 Unspoken Rules of Crypto Trading You MUST Know",
      "topic": "Advanced Crypto Trading Strategies",
      "storyline": "Detailed breakdown of trading psychology and risk management",
      "script_outline": "Hook -> Rules -> Conclusion"
    }
  ]
}
```

## Files Overview

| File | Purpose |
|------|---------|
| `run_pipeline.py` | Main orchestrator for all pipeline stages |
| `collectors/*.py` | Data collection from multiple platforms |
| `processors/data_cleaner.py` | Data validation and cleaning |
| `agents/pattern_agent.py` | Ollama-powered pattern analysis |
| `agents/idea_agent.py` | Ollama-powered content generation |
| `workflow/n8n_crypto_automation.json` | n8n automation workflow |
| `prompts/*.txt` | LLM prompts for analysis and generation |


