
import streamlit as st
from pypdf import PdfReader

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)

from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.pagesizes import A4

from io import BytesIO
from xml.sax.saxutils import escape


# --------------------------------
# PAGE SETTINGS
# --------------------------------

st.set_page_config(
    page_title="Resume Job Match Agent",
    page_icon="📄",
    layout="wide"
)


# --------------------------------
# WEBSITE TITLE
# --------------------------------

st.title("📄 Resume and Job Match Agent")

st.write(
    "Upload your resume and find how well "
    "it matches your dream job."
)

st.divider()


# --------------------------------
# RESUME UPLOAD
# --------------------------------

st.header("1. Upload Your Resume")

resume = st.file_uploader(
    "Choose your resume PDF",
    type=["pdf"]
)


# --------------------------------
# JOB DESCRIPTION
# --------------------------------

st.header("2. Enter Job Description")

job = st.text_area(
    "Paste the job description here",
    height=180
)


# --------------------------------
# SKILLS DATABASE
# --------------------------------

skills = [
    "python",
    "java",
    "sql",
    "html",
    "css",
    "javascript",
    "machine learning",
    "communication",
    "teamwork",
    "problem solving",
    "data analysis",
    "streamlit",
    "django",
    "flask",
    "excel",
    "c",
    "c++",
    "react",
    "node.js",
    "database management",
    "project management"
]


st.divider()


# --------------------------------
# ANALYZE RESUME
# --------------------------------

if st.button("🔍 Analyze Resume", type="primary"):

    if resume is None:

        st.warning("Please upload your resume PDF.")

    elif not job.strip():

        st.warning("Please enter a job description.")

    else:

        try:

            # Read PDF

            reader = PdfReader(resume)

            resume_text = ""

            for page in reader.pages:

                resume_text += page.extract_text() or ""

            resume_text = resume_text.lower()

            job_text = job.lower()


            if not resume_text.strip():

                st.error(
                    "Could not extract text from this PDF. "
                    "Please upload a text-based PDF."
                )

            else:

                # --------------------------------
                # CALCULATE MATCH SCORE
                # --------------------------------

                vectorizer = TfidfVectorizer()

                vectors = vectorizer.fit_transform(
                    [resume_text, job_text]
                )

                score = cosine_similarity(
                    vectors[0:1],
                    vectors[1:2]
                )[0][0] * 100


                # --------------------------------
                # FIND REQUIRED SKILLS
                # --------------------------------

                required_skills = []

                for skill in skills:

                    if skill in job_text:

                        required_skills.append(skill)


                # --------------------------------
                # MATCHING AND MISSING SKILLS
                # --------------------------------

                matching_skills = []

                missing_skills = []

                for skill in required_skills:

                    if skill in resume_text:

                        matching_skills.append(skill)

                    else:

                        missing_skills.append(skill)


                # --------------------------------
                # DASHBOARD
                # --------------------------------

                st.success(
                    "Resume analyzed successfully!"
                )

                st.header("📊 Resume Analysis Dashboard")


                col1, col2, col3 = st.columns(3)

                with col1:

                    st.metric(
                        "Match Score",
                        f"{score:.2f}%"
                    )

                with col2:

                    st.metric(
                        "Matching Skills",
                        len(matching_skills)
                    )

                with col3:

                    st.metric(
                        "Missing Skills",
                        len(missing_skills)
                    )


                # --------------------------------
                # COMPATIBILITY
                # --------------------------------

                st.subheader("Resume Compatibility")

                st.progress(int(score))

                st.write(
                    f"Your resume has a {score:.2f}% "
                    "text similarity with the job description."
                )

                st.divider()


                # --------------------------------
                # MATCHING SKILLS
                # --------------------------------

                st.header("✅ Matching Skills")

                if matching_skills:

                    for skill in matching_skills:

                        st.success(skill.title())

                else:

                    st.info("No matching skills found.")


                # --------------------------------
                # MISSING SKILLS
                # --------------------------------

                st.header("❌ Missing Skills")

                if missing_skills:

                    for skill in missing_skills:

                        st.error(skill.title())

                else:

                    st.success("No missing skills found!")


                st.divider()


                # --------------------------------
                # IMPROVEMENT SUGGESTIONS
                # --------------------------------

                st.header(
                    "💡 Resume Improvement Suggestions"
                )

                if missing_skills:

                    st.write(
                        "Consider developing these skills "
                        "if they are relevant to your career:"
                    )

                    for skill in missing_skills:

                        st.write("- Learn " + skill.title())

                else:

                    st.write(
                        "Your resume includes all the "
                        "skills detected in the job description."
                    )


                st.write("Other suggestions:")

                suggestions = [
                    "Add relevant academic projects.",
                    "Include practical work experience.",
                    "Highlight your achievements.",
                    "Use clear and professional formatting."
                ]

                for suggestion in suggestions:

                    st.write("- " + suggestion)


                st.divider()


                # --------------------------------
                # PDF REPORT GENERATION
                # --------------------------------

                st.header("📥 Download Your Analysis Report")

                pdf_buffer = BytesIO()

                pdf = SimpleDocTemplate(
                    pdf_buffer,
                    pagesize=A4
                )

                styles = getSampleStyleSheet()

                report = []

                # Report title

                report.append(
                    Paragraph(
                        "Resume and Job Match Report",
                        styles["Title"]
                    )
                )

                report.append(Spacer(1, 20))


                # Match score

                report.append(
                    Paragraph(
                        f"Resume Match Score: {score:.2f}%",
                        styles["Heading2"]
                    )
                )

                report.append(Spacer(1, 15))


                # Matching skills

                report.append(
                    Paragraph(
                        "Matching Skills",
                        styles["Heading2"]
                    )
                )

                if matching_skills:

                    for skill in matching_skills:

                        report.append(
                            Paragraph(
                                "&#8226; " + escape(skill.title()),
                                styles["Normal"]
                            )
                        )

                else:

                    report.append(
                        Paragraph(
                            "No matching skills found.",
                            styles["Normal"]
                        )
                    )


                report.append(Spacer(1, 15))


                # Missing skills

                report.append(
                    Paragraph(
                        "Missing Skills",
                        styles["Heading2"]
                    )
                )

                if missing_skills:

                    for skill in missing_skills:

                        report.append(
                            Paragraph(
                                "&#8226; " + escape(skill.title()),
                                styles["Normal"]
                            )
                        )

                else:

                    report.append(
                        Paragraph(
                            "No missing skills found.",
                            styles["Normal"]
                        )
                    )


                report.append(Spacer(1, 15))


                # Suggestions

                report.append(
                    Paragraph(
                        "Improvement Suggestions",
                        styles["Heading2"]
                    )
                )

                for suggestion in suggestions:

                    report.append(
                        Paragraph(
                            "&#8226; " + escape(suggestion),
                            styles["Normal"]
                        )
                    )


                # Create PDF

                pdf.build(report)

                pdf_buffer.seek(0)


                # Download button

                st.download_button(
                    label="📄 Download PDF Report",
                    data=pdf_buffer.getvalue(),
                    file_name="Resume_Analysis_Report.pdf",
                    mime="application/pdf"
                )


                st.success(
                    "Your PDF report is ready to download!"
                )


                # --------------------------------
                # DISCLAIMER
                # --------------------------------

                st.divider()

                st.info(
                    "Note: This application uses keyword-based "
                    "skill detection and TF-IDF text similarity. "
                    "The score is not a guaranteed hiring probability."
                )


        except Exception as e:

            st.error(
                "Something went wrong while analyzing "
                "your resume."
            )

            st.write(str(e))


# --------------------------------
# FOOTER
# --------------------------------

st.divider()

st.caption(
    "Resume and Job Match Agent | Python + Streamlit"
)
