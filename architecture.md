# 🚀 AI Content Discovery & Generation Pipeline (n8n + Ollama)

## 🧭 Overview
This workflow automates the process of collecting trending data, analyzing viral patterns, and generating content ideas using AI agents.



## ⏰ Trigger

- **n8n Cron Trigger**
  - Runs on a scheduled interval to start the pipeline

---

## 📥 Data Collection Layer

Aggregates content from multiple platforms:

- 🎥 YouTube Collector  
- 🐦 Twitter/X Collector  
- 👽 Reddit Collector  
- 📰 Crypto News Collector  

➡️ All data flows into a centralized **Data Collection Agent**

---

## 🧹 Data Processing Layer

Cleans and prepares raw data for analysis:

- Remove Duplicates  
- Normalize Text  
- Filter Spam  
- Calculate Engagement Score  

➡️ Output: Clean, structured dataset

---

## 🧠 AI Analysis Layer (Ollama)

### 🔍 Pattern Analysis Agent

- Extract Viral Hooks  
- Identify Narratives  
- Find Trending Topics  
- Analyze Storytelling Patterns  
- Detect Emotional Triggers  

### 💡 Idea Generation Agent

- Instagram Reels Ideas  
- YouTube Video Concepts  
- Twitter Thread Ideas  

---

## 📤 Output Layer

- JSON Formatter  
- Save Outputs:
  - `content_ideas.json`
  - `viral_patterns.txt`

---