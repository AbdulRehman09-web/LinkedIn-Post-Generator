# 🚀 AI Viral LinkedIn Post Generator

An AI-powered system that automatically generates high-quality, SEO-optimized LinkedIn posts using LLMs, trending topics, viral scoring, and reach prediction.

This project demonstrates production-level AI application architecture using Streamlit, LangChain, LLMs, and optimization pipelines.

---

## 📌 Overview

The **AI Viral LinkedIn Post Generator** helps users create engaging LinkedIn posts optimized for:

- 🔥 Virality
- 📈 Engagement
- 🎯 SEO visibility
- 🚀 Reach prediction
- 📊 AI scoring

The system continuously improves generated posts until a target viral score is achieved.

---

## ✨ Features

### 🧠 AI Post Generation
- Generates LinkedIn posts using LLMs
- Few-shot learning based generation
- Category-based content creation

### 🔥 Viral Optimization Loop
- Auto-regenerates posts until target virality is reached
- Engagement + quality scoring
- SEO keyword optimization

### 📊 AI Post Evaluation
- Engagement scoring
- Quality scoring
- Viral score calculation
- Keyword coverage analysis

### 📈 Reach Prediction
Predicts:

- Impressions
- Likes
- Comments
- Shares

### 🏷️ Smart Hashtag Generation
- AI-generated viral hashtags
- SEO hashtags
- Trending hashtags integration

### 🔍 Trending AI Topics Integration
- Fetches real-time AI news
- Generates content based on trending topics

### 🎨 Streamlit UI
- Clean interactive interface
- Real-time metrics display
- Viral score visualization

---

## 🏗️ System Architecture

```

User Input → Post Generator → LLM → Post Optimization Loop → Evaluation Engine → Viral Score → Reach Prediction → UI Display

````

### Components

| Module | Purpose |
|---|---|
| `app.py` | Streamlit UI |
| `post_generator.py` | Core generation pipeline |
| `llm_helper.py` | LLM wrapper + retry logic |
| `few_shot.py` | Training examples filtering |
| `news_fetcher.py` | Trending AI topics |
| `viral_hashtag_predictor.py` | AI hashtag prediction |
| `utils.py` | Scoring + keyword coverage |
| `preprocess.py` | Dataset preprocessing |

---

## ⚙️ Tech Stack

- Python 3.11+
- Streamlit
- LangChain
- Groq LLM API
- Pandas
- BeautifulSoup
- PyTrends
- Docker

---

## 🧪 How It Works

1. User selects:
   - Category
   - Language
   - Post length

2. System:
   - Fetches trending topics
   - Generates post using LLM
   - Adds hashtags
   - Evaluates engagement & quality
   - Calculates viral score
   - Re-optimizes until target reached

3. Outputs:
   - Optimized post
   - Viral score
   - AI reach prediction

---

## 🚀 Installation

### Clone Repository

```bash
git clone https://github.com/yourusername/linkedin-post-generator.git
cd linkedin-post-generator
````

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Create `.env`

```
GROQ_API_KEY=your_api_key_here
```

### Run Application

```bash
streamlit run app.py
```

---

## 🐳 Run With Docker

```bash
docker build -t linkedin-post-generator .
docker run -p 8501:8501 linkedin-post-generator
```

---

## 📂 Project Structure

```
LinkedIn-Post-Generator/
│
├── app.py
├── post_generator.py
├── llm_helper.py
├── few_shot.py
├── news_fetcher.py
├── viral_hashtag_predictor.py
├── utils.py
├── preprocess.py
├── data/
├── requirements.txt
└── Dockerfile
```

---

## 🎯 Use Cases

* Personal branding
* Content marketing automation
* Social media management
* AI content generation research
* LLM application development
* Growth optimization experiments

---

## 🔮 Future Improvements

* Stable Diffusion image generation for posts
* Real engagement prediction model
* LinkedIn API auto posting
* RAG-based knowledge posts
* Post history storage
* Multi-language support
* Performance analytics dashboard

---

## 🤝 Contributing

Pull requests are welcome. For major changes, please open an issue first.

---

## 📜 License

Apache License

---

## 👨‍💻 Author

**Abdul Rehman**

* AI Developer
* Web Developer
* Data Science Enthusiast

---

## ⭐ If You Like This Project

Give it a star ⭐ and share feedback!
