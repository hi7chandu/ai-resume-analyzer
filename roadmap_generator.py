"""Module 6 (part 2): rule-based learning roadmap."""

TOPICS = {
    "FastAPI": "FastAPI basics: routes, request/response models, serve an ML model",
    "Docker": "Docker fundamentals: images, containers, Dockerfile for your app",
    "MLflow": "MLflow: track experiments and register models",
    "Cloud Deployment": "Deploy an app to Streamlit Cloud / Render / AWS",
    "SQL": "SQL: SELECT, JOIN, GROUP BY, window functions",
    "Excel": "Excel: pivot tables, lookups, charts",
    "Power BI": "Power BI: build an interactive dashboard from a dataset",
    "Pandas": "Pandas: cleaning, groupby, merge on a real dataset",
    "Statistics": "Statistics: distributions, hypothesis testing, correlation",
    "Machine Learning": "ML basics: regression, classification, evaluation metrics",
    "scikit-learn": "scikit-learn: pipelines, train/test split, cross-validation",
    "Deep Learning": "Deep learning: neural networks with PyTorch or TensorFlow",
    "LLM": "LLMs: prompting, APIs (Gemini/Groq/OpenAI), limitations",
    "RAG": "RAG: embeddings + vector search + answer generation",
    "LangChain": "LangChain: chains, prompt templates, retrievers",
    "NLP": "NLP: tokenization, TF-IDF, text classification",
    "Transformers": "Transformers: attention idea and fine-tuning a small model",
    "Hugging Face": "Hugging Face: pipelines and model hub",
    "OpenCV": "OpenCV: read, filter and detect objects in images",
    "CNN": "CNNs: build an image classifier",
    "YOLO": "YOLO: run object detection on your own images",
    "Git": "Git & GitHub: commits, branches, pull requests",
    "Flask": "Flask: build a small web app with routes and templates",
    "Django": "Django: models, views and a CRUD project",
    "REST APIs": "REST APIs: design and consume JSON endpoints",
}


def generate_roadmap(missing_skills, max_weeks=6):
    """One focus per week, in the order given (most important first)."""
    steps = []
    for i, skill in enumerate(missing_skills[:max_weeks], start=1):
        steps.append(f"Week {i}: " + TOPICS.get(skill, f"Learn {skill} basics and use it in a mini project"))
    return steps
