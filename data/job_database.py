# data/job_database.py

JOB_DATABASE = {
    "Data Scientist": {
        "technical_skills": {
            "python": 95, "sql": 90, "machine learning": 90, "pandas": 85,
            "scikit-learn": 80, "deep learning": 75, "nlp": 75, "tensorflow": 70,
            "pytorch": 70, "statistics": 85, "data visualization": 80
        },
        "soft_skills": {"critical thinking": 85, "communication": 90, "problem solving": 90},
        "learning_paths": {
            "machine learning": {"course": "Coursera ML Specialization", "project": "Customer Churn Prediction", "timeline": "4-6 weeks"},
            "deep learning": {"course": "DeepLearning.AI", "project": "Image Classification CNN", "timeline": "6-8 weeks"},
            "nlp": {"course": "Hugging Face NLP", "project": "Resume Matcher", "timeline": "3-4 weeks"}
        },
        "interview_questions": {
            "machine learning": [
                ("Explain the bias-variance tradeoff and how regularization helps prevent overfitting.", "Hint: Discuss how high bias causes underfitting, high variance causes overfitting, and L1/L2 regularization penalizes large weights."),
                ("How do you evaluate a model with highly imbalanced class distributions?", "Hint: Mention precision, recall, F1-score, and techniques like SMOTE or class weighting.")
            ],
            "nlp": [
                ("What is the difference between TF-IDF and dense word embeddings?", "Hint: TF-IDF relies on sparse frequency counts, while dense embeddings (Word2Vec/BERT) capture semantic meaning and context."),
            ],
            "general": [
                ("Walk us through an end-to-end data pipeline you designed.", "Hint: Start from data ingestion, cleaning, transformation, model training, and deployment.")
            ]
        }
    },
    "Backend Developer": {
        "technical_skills": {
            "python": 90, "java": 85, "django": 75, "flask": 75, "fastapi": 80,
            "postgresql": 85, "mongodb": 75, "rest api": 90, "docker": 85,
            "git": 85, "aws": 70
        },
        "soft_skills": {"problem solving": 90, "team collaboration": 85, "debugging": 85},
        "learning_paths": {
            "docker": {"course": "Docker Mastery", "project": "Containerize a Web API", "timeline": "2-3 weeks"},
            "fastapi": {"course": "FastAPI Official Docs", "project": "Auth REST API", "timeline": "2 weeks"},
            "postgresql": {"course": "SQL & Relational DB Design", "project": "Optimized Schema with Indexing", "timeline": "3 weeks"}
        },
        "interview_questions": {
            "docker": [
                ("What is the architectural difference between a Docker container and a VM?", "Hint: VMs virtualize the hardware and include a full guest OS. Containers virtualize the OS, sharing the host kernel, making them lighter."),
            ],
            "postgresql": [
                ("How do B-tree indexes speed up queries?", "Hint: They allow the database engine to find rows without scanning the entire table, reducing time complexity to O(log n).")
            ],
            "rest api": [
                ("Explain idempotent HTTP methods and give examples.", "Hint: Making multiple identical requests has the same effect as making a single request. Examples: GET, PUT, DELETE.")
            ],
            "general": [
                ("How do you design a system for high availability?", "Hint: Discuss load balancing, database replication, caching, and redundant microservices.")
            ]
        }
    },
    "Frontend Developer": {
        "technical_skills": {
            "javascript": 95, "typescript": 85, "react": 90, "html5": 90,
            "css3": 85, "tailwind css": 80, "redux": 75, "next.js": 80, "git": 80
        },
        "soft_skills": {"ui/ux sense": 85, "communication": 85, "adaptability": 80},
        "learning_paths": {
            "react": {"course": "Epic React", "project": "Interactive Kanban Board", "timeline": "4-5 weeks"},
            "typescript": {"course": "TypeScript: Complete Guide", "project": "Refactor a JS App to Strict Types", "timeline": "3 weeks"},
            "next.js": {"course": "Next.js Official Learn", "project": "Serverless E-Commerce Portal", "timeline": "3-4 weeks"}
        },
        "interview_questions": {
            "react": [
                ("Explain the Virtual DOM and how React's reconciliation works.", "Hint: React creates a lightweight memory representation of the UI, compares it with the previous state (diffing), and updates only what changed in the real DOM."),
            ],
            "typescript": [
                ("What are Generics in TypeScript and why use them?", "Hint: They allow you to create reusable components that work with a variety of types rather than a single one.")
            ],
            "general": [
                ("How do you optimize Core Web Vitals (LCP, FID, CLS)?", "Hint: Discuss lazy loading images, minimizing render-blocking JavaScript, and specifying image dimensions.")
            ]
        }
    },
    "Cloud / DevOps Engineer": {
        "technical_skills": {
            "linux": 90, "aws": 90, "docker": 90, "kubernetes": 85,
            "terraform": 85, "ci/cd": 85, "bash": 80, "python": 75, "monitoring": 75
        },
        "soft_skills": {"incident response": 90, "communication": 80, "problem solving": 90},
        "learning_paths": {
            "kubernetes": {"course": "CKA Certification Guide", "project": "Deploy Auto-scaling Cluster", "timeline": "6-8 weeks"},
            "terraform": {"course": "HashiCorp Terraform Associate", "project": "Automated VPC Setup", "timeline": "3-4 weeks"},
            "ci/cd": {"course": "GitLab CI / GitHub Actions", "project": "Zero-Downtime Deployment Pipeline", "timeline": "2-3 weeks"}
        },
        "interview_questions": {
            "kubernetes": [
                ("What is the difference between an Ingress and a LoadBalancer?", "Hint: LoadBalancer gives a single IP per service. Ingress acts as a smart router, routing traffic to multiple services from a single IP based on HTTP routes.")
            ],
            "terraform": [
                ("How does Terraform manage state?", "Hint: It uses a state file (terraform.tfstate) to map real-world resources to your configuration, keep track of metadata, and improve performance.")
            ],
            "general": [
                ("Describe how you would design a zero-downtime deployment.", "Hint: Mention Blue-Green deployments or Rolling Updates where new instances are spun up and verified before tearing down old ones.")
            ]
        }
    }
}

ACTION_VERBS = [
    "developed", "designed", "implemented", "engineered", "built", "optimized",
    "led", "reduced", "increased", "delivered", "architected", "automated", "created"
]