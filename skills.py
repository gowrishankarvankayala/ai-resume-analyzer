# A simple dictionary: category -> list of skills.
# You can keep adding more skills here to make the tool smarter.

SKILLS_DB = {
    "Programming": [
        "python", "java", "c", "c++", "c#", "javascript", "typescript",
        "go", "kotlin", "swift", "php", "ruby", "r", "sql",
    ],
    "Web": [
        "html", "css", "react", "angular", "vue", "node.js", "express",
        "django", "flask", "fastapi", "spring boot", "bootstrap", "tailwind",
        "rest api",
    ],
    "Data & AI": [
        "machine learning", "deep learning", "nlp", "computer vision",
        "pandas", "numpy", "scikit-learn", "tensorflow", "keras", "pytorch",
        "matplotlib", "seaborn", "power bi", "tableau", "excel",
        "data analysis", "data visualization", "statistics",
    ],
    "Database": [
        "mysql", "postgresql", "mongodb", "sqlite", "oracle", "firebase", "redis",
    ],
    "Tools & Cloud": [
        "git", "github", "docker", "kubernetes", "aws", "azure", "gcp",
        "linux", "jira", "postman", "ci/cd", "jenkins",
    ],
    "Soft Skills": [
        "communication", "teamwork", "leadership", "problem solving",
        "time management", "critical thinking", "adaptability",
    ],
}

# Flat list of every skill (used for searching)
ALL_SKILLS = [skill for group in SKILLS_DB.values() for skill in group]

# Strong action verbs recruiters like to see
ACTION_VERBS = [
    "developed", "built", "designed", "created", "implemented", "led",
    "managed", "analyzed", "improved", "optimized", "automated", "deployed",
    "launched", "collaborated", "achieved", "reduced", "increased", "trained",
]