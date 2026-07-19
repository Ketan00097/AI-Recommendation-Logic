# Tech Stack Recommender

A content-based recommendation engine that matches a user's skills to the most relevant job roles using TF-IDF vectorization and Cosine Similarity.

Developed as part of the Artificial Intelligence Internship at DecodeLabs, Batch 2026, under Project 3: AI Recommendation Logic.

---

## Internship Details

| | |
|---|---|
| Organization | DecodeLabs |
| Program | Artificial Intelligence Internship |
| Batch | 2026 |
| Project | Project 3 — AI Recommendation Logic |
| Website | www.decodelabs.tech |

---

## Overview

Modern digital platforms rely on recommendation engines to reduce choice overload and connect users to relevant content before their needs are explicitly stated. This project applies that same principle to career guidance: given a set of raw skills, it recommends the job roles that best align with them.

Unlike collaborative filtering, which depends on historical behavior from other users, this system uses content-based filtering. It maps user skills and job-role requirements into the same numerical vector space and measures their alignment directly, without requiring any prior interaction data.

---

## How It Works

The system follows a four-stage pipeline:

| Stage | Description |
|---|---|
| Ingestion | Captures a minimum of three user-provided skills |
| Scoring | Converts skills into TF-IDF vectors and computes Cosine Similarity against each job role |
| Sorting | Ranks all job roles in descending order of similarity score |
| Filtering | Truncates the ranked list to the top three matches |

### Why TF-IDF

A simple overlap count treats every skill equally, so a common skill like "Python" counts the same as a specific one like "Kubernetes." TF-IDF corrects this by reducing the weight of frequently occurring terms and increasing the weight of rare, descriptive ones, producing more meaningful matches.

### Why Cosine Similarity

Cosine Similarity measures the angle between two vectors rather than their magnitude. This makes it well suited for comparing a short user skill list against job roles that may list many more skills, since the comparison is based on the direction of the vectors rather than their length.

---

## Project Structure

```
tech-stack-recommender/
├── raw_skills.csv              Job role dataset with associated skills
├── tech_stack_recommender.py   Main recommendation engine
└── README.md
```

---

## Installation

```bash
git clone https://github.com/your-username/tech-stack-recommender.git
cd tech-stack-recommender
pip install pandas scikit-learn
```

---

## Usage

Run the script and enter at least three skills when prompted:

```bash
python3 tech_stack_recommender.py
```

Example input:

```
Your skills: Python, Cloud Computing, Automation
```

Example output:

```
==================================================
YOUR SKILLS: Python, Cloud Computing, Automation
==================================================
TOP RECOMMENDED CAREER PATHS:

1. Site Reliability Engineer  —  49.5% match
   Skills needed: Linux, Automation, Kubernetes, Cloud Computing, Python, CI/CD

2. Data Engineer  —  44.4% match
   Skills needed: Python, SQL, ETL, Data Pipelines, Cloud Computing

3. Network Engineer  —  41.7% match
   Skills needed: Networking, Security, Firewalls, Automation, Linux
```

---

## Dataset

`raw_skills.csv` contains job roles paired with representative skill sets, acting as the item catalog for the recommendation engine. Additional roles can be added without modifying any code.

| Column | Description |
|---|---|
| job_role | Name of the job title |
| skills | Comma-separated list of core skills associated with the role |

---

## Technology

- Python
- Pandas
- Scikit-learn (TfidfVectorizer, cosine_similarity)

---

## Possible Extensions

- Replace the job-role dataset with movies, products, or courses to reuse the same engine for a different domain
- Add a web interface using Flask or Streamlit
- Introduce weighted skill importance rather than treating all input skills equally
- Handle the cold-start problem with a trending or popularity-based fallback when no meaningful overlap is found

---

## Acknowledgment

This project was completed as part of the Artificial Intelligence Internship program at DecodeLabs. It reflects the practical application of recommendation system concepts covered during the internship, including vector mapping, TF-IDF weighting, and similarity-based ranking.

## License

This project is available for educational and personal use.