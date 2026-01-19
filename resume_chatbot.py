"""
resume_chatbot.py
===================

This simple command‑line chatbot helps a job seeker construct an
Applicant‑Tracking‑System (ATS) friendly resume.

The program guides the user through a series of questions to collect
personal information, employment history, education, skills and other
important details. It also accepts a job description to extract
important keywords that recruiters are likely to search for. The
resulting resume is assembled into a clean, minimalistic template with
logical sections and quantifiable achievements when provided.

The code is intentionally written to avoid external dependencies: it
does not call any external APIs or web services. Simple natural
language processing is handled using Python’s built‑in tools such as
`re` and `collections.Counter`. If you need more sophisticated
language analysis, consider integrating packages like `nltk` or
`spaCy` in the future.

Usage
-----

Run this script with Python 3 from a terminal:

    python3 resume_chatbot.py

Follow the prompts to enter your information. At the end, the program
generates a text file called `generated_resume.txt` in the same
directory, containing your formatted resume.

Note: For privacy, avoid entering sensitive personal data (e.g., full
address, birthdate) into the chatbot. You can always edit the
resulting file to add or remove details before sharing it with
employers.

"""

import os
import re
from collections import Counter
from pathlib import Path


class ResumeChatbot:
    """A simple conversational resume builder."""

    def __init__(self):
        self.resume_data = {
            "name": "",
            "title": "",
            "contact": "",
            "summary": "",
            "experiences": [],
            "education": [],
            "skills": [],
            "additional": [],
            "job_description": "",
            "keywords": [],
        }

    def run(self):
        self._greet()
        self._collect_basic_info()
        self._collect_summary()
        self._collect_experiences()
        self._collect_education()
        self._collect_skills()
        self._collect_additional()
        self._collect_job_description()
        self._extract_keywords()
        self._show_keywords()
        self._generate_resume_file()
        print("\nYour resume has been generated and saved as 'generated_resume.txt'.")

    def _greet(self):
        print("Hello! I'm your resume assistant. I'll help you build a professional and ATS‑friendly resume.")
        print("Let's get started. If you wish to skip a question, just press Enter.\n")

    def _collect_basic_info(self):
        self.resume_data["name"] = input("What is your full name? (e.g., Jane Doe) ").strip()
        self.resume_data["title"] = input("What professional title would you like to display? (e.g., Marketing Manager) ").strip()
        contact = input("Enter your phone number, email, and city/state (one line).\n"
                       "For example: 555‑123‑4567 | jane@example.com | Raleigh, NC\n").strip()
        self.resume_data["contact"] = contact

    def _collect_summary(self):
        print("\nProfessional Summary: A brief (2–3 sentences) overview of your experience, strengths and goals.")
        summary = input("Enter your professional summary: ").strip()
        self.resume_data["summary"] = summary

    def _collect_experiences(self):
        print("\nLet's add your work experience.")
        while True:
            add = input("Would you like to add a job? (y/n) ").strip().lower()
            if add != 'y':
                break
            title = input("Job title: ").strip()
            company = input("Company name: ").strip()
            location = input("Location (City, State): ").strip()
            start = input("Start date (e.g., Jan 2022): ").strip()
            end = input("End date or 'Present': ").strip()
            print("Enter bullet points describing your achievements in this role.")
            print("Include quantifiable results where possible (e.g., 'Increased sales by 30%').")
            bullets = []
            while True:
                bullet = input("- ").strip()
                if not bullet:
                    break
                bullets.append(bullet)
            self.resume_data["experiences"].append({
                "title": title,
                "company": company,
                "location": location,
                "start": start,
                "end": end,
                "bullets": bullets,
            })

    def _collect_education(self):
        print("\nLet's add your education.")
        while True:
            add = input("Would you like to add a degree? (y/n) ").strip().lower()
            if add != 'y':
                break
            degree = input("Degree (e.g., Bachelor of Science in Marketing): ").strip()
            school = input("School name (e.g., University of North Carolina): ").strip()
            location = input("Location (City, State): ").strip()
            year = input("Year of graduation (e.g., 2019): ").strip()
            self.resume_data["education"].append({
                "degree": degree,
                "school": school,
                "location": location,
                "year": year,
            })

    def _collect_skills(self):
        print("\nList your skills (technical and soft). Separate each skill with a comma.")
        skills = input("Skills: ").strip()
        if skills:
            self.resume_data["skills"] = [s.strip() for s in skills.split(',') if s.strip()]

    def _collect_additional(self):
        print("\nDo you have any additional sections like certifications, awards or publications?")
        while True:
            add = input("Would you like to add an additional item? (y/n) ").strip().lower()
            if add != 'y':
                break
            section_title = input("Section title (e.g., Certifications, Awards, Publications): ").strip()
            details = input("Details: ").strip()
            self.resume_data["additional"].append({"title": section_title, "details": details})

    def _collect_job_description(self):
        print("\nIf you have a job description for the position you're applying to, paste it here.")
        print("This helps the chatbot suggest keywords to include.")
        desc = input("Job description (optional): ")
        self.resume_data["job_description"] = desc

    def _extract_keywords(self, top_n: int = 10):
        """Extract simple keyword candidates from the job description."""
        text = self.resume_data["job_description"]
        if not text:
            return
        # Lowercase and split into words
        words = re.findall(r"[A-Za-z0-9]+", text.lower())
        # Remove common stop words (a minimal list)
        stop_words = set([
            'and', 'or', 'the', 'a', 'an', 'in', 'of', 'to', 'with', 'for',
            'on', 'at', 'by', 'from', 'as', 'is', 'are', 'be', 'this', 'that',
            'will', 'may', 'can', 'should', 'have', 'has', 'had', 'you', 'we'
        ])
        filtered = [w for w in words if w not in stop_words and len(w) > 2]
        counts = Counter(filtered)
        common = counts.most_common(top_n)
        self.resume_data["keywords"] = [word for word, _ in common]

    def _show_keywords(self):
        if not self.resume_data["keywords"]:
            return
        print("\nBased on the job description, here are some important keywords you might want to incorporate:")
        print(", ".join(self.resume_data["keywords"]))
        print("Feel free to add relevant ones to your skills or experience bullet points before finalizing your resume.")

    def _generate_resume_file(self):
        """Generate a resume text file using the collected data."""
        lines = []
        # Header
        lines.append(self.resume_data["name"].upper())
        if self.resume_data["title"]:
            lines.append(self.resume_data["title"])
        lines.append(self.resume_data["contact"])
        lines.append("")
        # Summary
        if self.resume_data["summary"]:
            lines.append("SUMMARY")
            lines.append(self.resume_data["summary"])
            lines.append("")
        # Experience
        if self.resume_data["experiences"]:
            lines.append("PROFESSIONAL EXPERIENCE")
            for exp in self.resume_data["experiences"]:
                header = f"{exp['title']} | {exp['company']} – {exp['location']}"
                date_range = f"{exp['start']} – {exp['end']}"
                lines.append(header)
                lines.append(date_range)
                for bullet in exp['bullets']:
                    lines.append(f"• {bullet}")
                lines.append("")
        # Education
        if self.resume_data["education"]:
            lines.append("EDUCATION")
            for edu in self.resume_data["education"]:
                edu_header = f"{edu['degree']} | {edu['school']} – {edu['location']}"
                lines.append(edu_header)
                if edu['year']:
                    lines.append(f"Graduated: {edu['year']}")
                lines.append("")
        # Skills
        if self.resume_data["skills"]:
            lines.append("SKILLS")
            lines.append(", ".join(self.resume_data["skills"]))
            lines.append("")
        # Additional sections
        for item in self.resume_data["additional"]:
            lines.append(item["title"].upper())
            lines.append(item["details"])
            lines.append("")
        # Write to file
        output_path = Path(__file__).parent / "generated_resume.txt"
        with open(output_path, "w", encoding="utf-8") as f:
            f.write("\n".join(lines))


if __name__ == "__main__":
    bot = ResumeChatbot()
    try:
        bot.run()
    except KeyboardInterrupt:
        print("\nSession ended.")