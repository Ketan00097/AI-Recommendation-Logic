"""
====================================================
 PROJECT 3 — AI RECOMMENDATION LOGIC
 Tech Stack Recommender
 DecodeLabs | Batch 2026
====================================================

This script follows the exact pipeline taught in the deck:

    INPUT (User State) -> PROCESS (Similarity Logic) -> OUTPUT (Top-N List)

4 Steps:
    1. Ingestion  -> take user skills
    2. Scoring    -> TF-IDF + Cosine Similarity
    3. Sorting    -> rank by score, highest first
    4. Filtering  -> keep only Top-N results
"""

import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def get_user_skills():
    print("Enter at least 3 skills, separated by commas.")
    print("Example: Python, Cloud Computing, Automation")
    text = input("Your skills: ")

    skills = [s.strip() for s in text.split(",") if s.strip()]

    if len(skills) < 3:
        print("Please enter at least 3 skills!")
        return get_user_skills() 
    return skills


def calculate_similarity(catalog, user_skills):

    job_texts = catalog["skills"].tolist()

    user_text = ", ".join(user_skills)

    all_texts = job_texts + [user_text]

    vectorizer = TfidfVectorizer()
    tfidf_matrix = vectorizer.fit_transform(all_texts)

    job_vectors = tfidf_matrix[:-1]
    user_vector = tfidf_matrix[-1]

    scores = cosine_similarity(user_vector, job_vectors)[0]

    catalog["match_score"] = scores
    return catalog


def sort_by_score(catalog):
    return catalog.sort_values("match_score", ascending=False)


def get_top_matches(catalog, top_n=3):
    return catalog.head(top_n)


def show_results(user_skills, top_matches):
    print("\n" + "=" * 50)
    print("YOUR SKILLS:", ", ".join(user_skills))
    print("=" * 50)
    print("TOP RECOMMENDED CAREER PATHS:\n")

    rank = 1
    for _, row in top_matches.iterrows():
        percent = round(row["match_score"] * 100, 1)
        print(f"{rank}. {row['job_role']}  —  {percent}% match")
        print(f"   Skills needed: {row['skills']}\n")
        rank += 1


def main():
    print("=" * 50)
    print("   TECH STACK RECOMMENDER")
    print("   (Content-Based Filtering using TF-IDF + Cosine Similarity)")
    print("=" * 50 + "\n")

    catalog = pd.read_csv("dataset.csv")

    user_skills = get_user_skills()

    scored_catalog = calculate_similarity(catalog, user_skills)

    sorted_catalog = sort_by_score(scored_catalog)

    top_matches = get_top_matches(sorted_catalog, top_n=3)

    show_results(user_skills, top_matches)


if __name__ == "__main__":
    main()