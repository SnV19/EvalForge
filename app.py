import streamlit as st
import os
import shutil
import plotly.graph_objects as go

from utils.github_handler import clone_repo
from utils.zip_handler import extract_zip
from utils.file_scanner import scan_repository
from engines.code_engine import analyze_code_quality
from engines.documentation_engine import analyze_documentation
from engines.scalability_engine import analyze_scalability
from engines.innovation_engine import analyze_innovation

# ---------------- PAGE CONFIG ----------------
st.set_page_config(page_title="EvalForge", layout="wide")

os.makedirs("temp_repos", exist_ok=True)

st.title("EvalForge – Hackathon Project Evaluator")
st.markdown("AI-powered multi-dimensional repository evaluation dashboard.")

# ---------------- INPUTS ----------------
repo_url = st.text_input("Enter GitHub Repository URL")

uploaded_zip = st.file_uploader(
    "Or Upload ZIP File (Max 25MB)",
    type=["zip"]
)

problem_statement = st.text_area("Enter Problem Statement")

# ---------------- MAIN BUTTON ----------------
if st.button("Analyze Repository"):

    with st.spinner("Analyzing repository... Please wait."):

        # ---------- LOAD REPOSITORY ----------
        if repo_url:
            repo_path = clone_repo(repo_url)

        elif uploaded_zip:
            if uploaded_zip.size > 25 * 1024 * 1024:
                st.error("ZIP file too large. Maximum allowed size is 25MB.")
                st.stop()

            repo_path = extract_zip(uploaded_zip)

        else:
            st.error("Please provide a GitHub URL or upload a ZIP file.")
            st.stop()

        st.success("Repository Loaded Successfully!")

        # ---------- BASIC STATS ----------
        stats = scan_repository(repo_path)

        st.subheader("Repository Overview")
        st.write(f"Total Files: {stats['total_files']}")
        st.write(f"Total Lines of Code: {stats['total_lines']}")
        st.write("Languages Used:")
        st.write(stats["languages"])

        # ---------- CODE QUALITY ----------
        st.subheader("Code Quality Analysis")
        code_results = analyze_code_quality(repo_path)

        st.write(f"Code Quality Score: {code_results['score']}/100")
        st.write("Details:", code_results["reasoning"])

        if code_results["improvements"]:
            st.write("Suggested Improvements:")
            for item in code_results["improvements"]:
                st.write("-", item)

        # ---------- DOCUMENTATION ----------
        st.subheader("Documentation Analysis")
        doc_results = analyze_documentation(repo_path)

        st.write(f"Documentation Score: {doc_results['score']}/100")
        st.write("Details:", doc_results["reasoning"])

        if doc_results["improvements"]:
            st.write("Suggested Improvements:")
            for item in doc_results["improvements"]:
                st.write("-", item)

        # ---------- SCALABILITY ----------
        st.subheader("Scalability Risk Analysis")
        scalability_results = analyze_scalability(repo_path)

        st.write(f"Scalability Score: {scalability_results['score']}/100")
        st.write("Details:", scalability_results["reasoning"])

        if scalability_results["improvements"]:
            st.write("Suggested Improvements:")
            for item in scalability_results["improvements"]:
                st.write("-", item)

        # ---------- INNOVATION ----------
        st.subheader("Innovation Analysis")
        innovation_results = analyze_innovation(problem_statement)

        st.write(f"Innovation Score: {innovation_results['score']}/100")
        st.write("Details:", innovation_results["reasoning"])

        if innovation_results["improvements"]:
            st.write("Suggested Improvements:")
            for item in innovation_results["improvements"]:
                st.write("-", item)

        # ---------- OVERALL SCORE ----------
        st.subheader("Overall Evaluation")

        weights = {
            "code": 0.30,
            "documentation": 0.20,
            "scalability": 0.20,
            "innovation": 0.30
        }

        overall_score = (
            code_results["score"] * weights["code"] +
            doc_results["score"] * weights["documentation"] +
            scalability_results["score"] * weights["scalability"] +
            innovation_results["score"] * weights["innovation"]
        )

        overall_score = round(overall_score, 2)

        st.markdown(f"## 🎯 Overall Project Score: {overall_score}/100")

        # ---------- RADAR CHART ----------
        categories = ["Code Quality", "Documentation", "Scalability", "Innovation"]

        values = [
            code_results["score"],
            doc_results["score"],
            scalability_results["score"],
            innovation_results["score"]
        ]

        fig = go.Figure()

        fig.add_trace(go.Scatterpolar(
            r=values + [values[0]],
            theta=categories + [categories[0]],
            fill='toself'
        ))

        fig.update_layout(
            polar=dict(radialaxis=dict(visible=True, range=[0, 100])),
            showlegend=False
        )

        st.plotly_chart(fig)

        # ---------- CLEANUP ----------
        shutil.rmtree(repo_path, ignore_errors=True)