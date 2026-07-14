#!/usr/bin/env python3
"""
Generates a B.Tech Project Report for Edu Learners E-Learning Platform
Following Galgotias University Report Format (2025-26)
"""

from docx import Document
from docx.shared import Pt, Inches, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.section import WD_ORIENT
from docx.oxml.ns import qn
import os

doc = Document()

# ── Global Styles ──────────────────────────────────────────────────────
style = doc.styles['Normal']
font = style.font
font.name = 'Times New Roman'
font.size = Pt(12)
style.paragraph_format.line_spacing = 1.5

# Heading styles
for i in range(1, 4):
    h = doc.styles[f'Heading {i}']
    h.font.name = 'Times New Roman'
    h.font.color.rgb = RGBColor(0, 0, 0)
    h.font.bold = True
    if i == 1:
        h.font.size = Pt(16)
    elif i == 2:
        h.font.size = Pt(14)
    else:
        h.font.size = Pt(12)

# ── Helper Functions ──────────────────────────────────────────────────

def add_centered_text(text, size=12, bold=False, space_after=6, space_before=0):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.space_before = Pt(space_before)
    run = p.add_run(text)
    run.font.size = Pt(size)
    run.bold = bold
    run.font.name = 'Times New Roman'
    return p

def add_justified_text(text, size=12, bold=False, space_after=6, first_line_indent=None):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.space_after = Pt(space_after)
    if first_line_indent:
        p.paragraph_format.first_line_indent = Cm(first_line_indent)
    run = p.add_run(text)
    run.font.size = Pt(size)
    run.bold = bold
    run.font.name = 'Times New Roman'
    return p

def add_bullet(text, size=12, bold=False):
    p = doc.add_paragraph(style='List Bullet')
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.space_after = Pt(3)
    run = p.add_run(text)
    run.font.size = Pt(size)
    run.bold = bold
    run.font.name = 'Times New Roman'
    return p

def add_page_break():
    doc.add_page_break()

def set_section_margins(section):
    section.top_margin = Cm(2.54)
    section.bottom_margin = Cm(2.54)
    section.left_margin = Cm(3.81)
    section.right_margin = Cm(2.54)


# ── Set Margins ────────────────────────────────────────────────────────
for section in doc.sections:
    set_section_margins(section)


# ══════════════════════════════════════════════════════════════════════
#  TITLE PAGE (Page i — number does not appear)
# ══════════════════════════════════════════════════════════════════════

add_centered_text("A Project Report", size=16, bold=True, space_before=60)
add_centered_text("On", size=14)
add_centered_text("Edu Learners — An Interactive E-Learning Platform", size=18, bold=True, space_after=12)
add_centered_text("Project Id: BT0938", size=14, space_after=18)
add_centered_text("Submitted in partial fulfilment of the requirements for the award of the", size=12, space_after=6)
add_centered_text("BACHELOR OF TECHNOLOGY", size=16, bold=True, space_after=12)
add_centered_text("Session 2025-26", size=14)
add_centered_text("in", size=12)
add_centered_text("Computer Science and Engineering", size=14, bold=True, space_after=24)

add_centered_text("By", size=14)
add_centered_text("Utkarsh Kumar Singh (22SCSE1010266)", size=14, bold=True)
add_centered_text("Apoorv (22SCSE1012283)", size=14, bold=True, space_after=24)

add_centered_text("Under the guidance of", size=14)
add_centered_text("Mr. Ganesh Kumar Mahato", size=14, bold=True, space_after=24)

add_centered_text("SCHOOL OF COMPUTING SCIENCE AND ENGINEERING", size=12, bold=True)
add_centered_text("DEPARTMENT OF COMPUTER SCIENCE AND ENGINEERING", size=12, bold=True)
add_centered_text("GALGOTIAS UNIVERSITY, GREATER NOIDA", size=12, bold=True)
add_centered_text("INDIA", size=12, bold=True)
add_centered_text("June, 2026", size=12, bold=True)

add_page_break()


# ══════════════════════════════════════════════════════════════════════
#  CANDIDATE'S DECLARATION (Page ii)
# ══════════════════════════════════════════════════════════════════════

add_centered_text("SCHOOL OF COMPUTING SCIENCE AND ENGINEERING", size=12, bold=True, space_before=6)
add_centered_text("GALGOTIAS UNIVERSITY, GREATER NOIDA", size=12, bold=True, space_after=18)
add_centered_text("CANDIDATE'S DECLARATION", size=16, bold=True, space_after=18)

add_justified_text(
    'I/We hereby certify that the work which is being presented in the project, entitled '
    '"Edu Learners — An Interactive E-Learning Platform" in partial fulfillment of the '
    'requirements for the award of the B. Tech. (Computer Science and Engineering) submitted '
    'in the School of Computing Science and Engineering of Galgotias University, Greater Noida, '
    'is an original work carried out during the period of Aug, 2025 to Jun 2026, under the '
    'supervision of Mr. Ganesh Kumar Mahato, Department of Computer Science and Engineering, '
    'of School of Computing Science and Engineering, Galgotias University, Greater Noida.',
    space_after=12
)

add_justified_text(
    'The matter presented in the project has not been submitted by me/us for the award of any '
    'other degree of this or any other places.',
    space_after=24
)

add_justified_text("Utkarsh Kumar Singh (22SCSE1010266)", space_after=6)
add_justified_text("Apoorv (22SCSE1012283)", space_after=24)

add_justified_text(
    'This is to certify that the above statement made by the candidates is correct to the best of my knowledge.',
    space_after=12
)
add_justified_text("Mr. Ganesh Kumar Mahato", bold=True, space_after=3)
add_justified_text("Assistant Professor, Dept. of CSE", space_after=6)

add_page_break()


# ══════════════════════════════════════════════════════════════════════
#  CERTIFICATE (Page iii)
# ══════════════════════════════════════════════════════════════════════

add_centered_text("CERTIFICATE", size=16, bold=True, space_before=12, space_after=18)

add_justified_text(
    'This is to certify that Project Report entitled "Edu Learners — An Interactive E-Learning '
    'Platform" which is submitted by Utkarsh Kumar Singh and Apoorv in partial fulfillment of the requirement '
    'for the award of degree B. Tech. in Department of Computer Science and Engineering of '
    'School of Computing Science and Engineering, Galgotias University, Greater Noida, India '
    'is a record of the candidates\' own work carried out by them under my supervision. '
    'The matter embodied in this project is original and has not been submitted for the award '
    'of any other degree.',
    space_after=36
)

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.LEFT
p.paragraph_format.space_after = Pt(6)
run = p.add_run("Signature of Examiner(s)")
run.font.size = Pt(12)
run.font.name = 'Times New Roman'
run = p.add_run("                              Signature of Supervisor(s)")
run.font.size = Pt(12)
run.font.name = 'Times New Roman'

doc.add_paragraph()

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.LEFT
p.paragraph_format.space_after = Pt(6)
run = p.add_run("External Examiner")
run.font.size = Pt(12)
run.font.name = 'Times New Roman'
run = p.add_run("                                    Signature of Program Chair")
run.font.size = Pt(12)
run.font.name = 'Times New Roman'

doc.add_paragraph()
add_justified_text("Date:    June, 2026", space_after=3)
add_justified_text("Place: Greater Noida", space_after=6)

add_page_break()


# ══════════════════════════════════════════════════════════════════════
#  ACKNOWLEDGEMENT (Page iv)
# ══════════════════════════════════════════════════════════════════════

add_centered_text("ACKNOWLEDGEMENT", size=16, bold=True, space_before=12, space_after=18)

add_justified_text(
    'It gives us a great sense of pleasure to present the report of the B. Tech Project '
    'undertaken during B. Tech Final Year. We owe a special debt of gratitude to Mr. Ganesh '
    'Kumar Mahato, Department of Computer Science & Engineering, Galgotias University, '
    'Greater Noida, India for his constant support and guidance throughout the course of '
    'our work. His sincerity, thoroughness and perseverance have been a constant source '
    'of inspiration for us. It is only his cognizant efforts that our endeavors have seen '
    'light of the day.',
    space_after=12, first_line_indent=1.27
)

add_justified_text(
    'We also take the opportunity to acknowledge the contribution of the Dean, '
    'Department of Computer Science & Engineering, Galgotias University, Greater Noida, '
    'India for the full support and assistance during the development of the project.',
    space_after=12, first_line_indent=1.27
)

add_justified_text(
    'We also do not like to miss the opportunity to acknowledge the contribution of all faculty '
    'members of the department for their kind assistance and cooperation during the development '
    'of our project. Last but not the least, we acknowledge our friends for their contribution '
    'in the completion of the project.',
    space_after=24, first_line_indent=1.27
)

add_justified_text("Signature:", space_after=12)
add_justified_text("Name: Utkarsh Kumar Singh", space_after=3)
add_justified_text("Roll No.: 22SCSE1010266", space_after=12)
add_justified_text("Name: Apoorv", space_after=3)
add_justified_text("Roll No.: 22SCSE1012283", space_after=12)
add_justified_text("Date:", space_after=6)

add_page_break()


# ══════════════════════════════════════════════════════════════════════
#  ABSTRACT (Page v)
# ══════════════════════════════════════════════════════════════════════

add_centered_text("ABSTRACT", size=16, bold=True, space_before=12, space_after=18)

abstract_text = (
    'The rapid growth of internet accessibility and digital devices has transformed the way '
    'people learn and acquire new skills. Traditional classroom settings, while effective, '
    'often struggle to accommodate diverse learner schedules and geographical constraints. '
    'This project presents Edu Learners, a feature-rich, browser-based e-learning platform '
    'built using HTML5, CSS3, JavaScript, Bootstrap 5, and Supabase for backend authentication. '
    'The platform enables students to browse an extensive catalogue of courses spanning web '
    'development, programming languages, data science, cloud computing, and productivity tools. '
    'Each course page provides structured learning material including topic-wise study notes, '
    'embedded video lectures sourced from YouTube, and interactive multiple-choice quizzes that '
    'test comprehension at the end of every topic. Upon successful completion of all quizzes with '
    'a passing score of 80 per cent or above, learners receive a downloadable PDF certificate '
    'generated on the client side using the jsPDF library. The system incorporates role-based '
    'access control, distinguishing between student and teacher accounts, each redirected to '
    'a tailored dashboard after login. Additional features include a gamification layer with '
    'experience points, achievement badges, daily learning streaks, and a leaderboard to '
    'encourage sustained engagement. An AI-powered study chatbot, built with keyword matching '
    'against course notes, assists learners in real time without requiring an external API. '
    'The platform also offers dark mode toggling, multi-language support via Google Translate, '
    'and a fully responsive layout that adapts across mobile, tablet, and desktop viewports. '
    'Testing was carried out across Chrome, Firefox, and Safari browsers, and the interface was '
    'validated for usability and responsiveness. The outcome demonstrates that a well-designed '
    'front-end application, when paired with a lightweight backend-as-a-service like Supabase, '
    'can deliver a compelling and functional online learning experience without the overhead of '
    'a traditional server infrastructure.'
)

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
p.paragraph_format.space_after = Pt(12)
run = p.add_run(abstract_text)
run.font.size = Pt(12)
run.font.name = 'Times New Roman'
run.italic = True

add_page_break()


# ══════════════════════════════════════════════════════════════════════
#  TABLE OF CONTENTS (Page vi)
# ══════════════════════════════════════════════════════════════════════

add_centered_text("TABLE OF CONTENTS", size=16, bold=True, space_before=12, space_after=18)

toc_items = [
    ("DECLARATION", "ii"),
    ("CERTIFICATE", "iii"),
    ("ACKNOWLEDGEMENT", "iv"),
    ("ABSTRACT", "v"),
    ("LIST OF TABLES", "vii"),
    ("LIST OF FIGURES", "viii"),
    ("LIST OF ABBREVIATIONS", "ix"),
    ("", ""),
    ("CHAPTER 1    INTRODUCTION", "1"),
    ("   1.1  Background and Motivation", "1"),
    ("   1.2  Problem Statement", "2"),
    ("   1.3  Objectives", "3"),
    ("   1.4  Scope of the Project", "3"),
    ("   1.5  Organization of the Report", "4"),
    ("", ""),
    ("CHAPTER 2    LITERATURE REVIEW", "5"),
    ("   2.1  Existing E-Learning Platforms", "5"),
    ("   2.2  Technology Stack Analysis", "7"),
    ("   2.3  Gaps in Current Solutions", "8"),
    ("", ""),
    ("CHAPTER 3    SYSTEM DESIGN AND ARCHITECTURE", "9"),
    ("   3.1  System Architecture Overview", "9"),
    ("   3.2  Module Description", "10"),
    ("   3.3  Data Flow Diagram", "12"),
    ("   3.4  Use Case Diagram", "13"),
    ("   3.5  Database Design", "14"),
    ("", ""),
    ("CHAPTER 4    IMPLEMENTATION", "15"),
    ("   4.1  Development Environment and Tools", "15"),
    ("   4.2  Front-End Implementation", "16"),
    ("   4.3  Authentication Module", "18"),
    ("   4.4  Course Content Module", "19"),
    ("   4.5  Quiz and Assessment Engine", "20"),
    ("   4.6  Certificate Generation", "21"),
    ("   4.7  Gamification System", "22"),
    ("   4.8  AI Chatbot Integration", "23"),
    ("   4.9  Responsive Design and Accessibility", "24"),
    ("", ""),
    ("CHAPTER 5    TESTING AND RESULTS", "25"),
    ("   5.1  Testing Methodology", "25"),
    ("   5.2  Test Cases and Results", "26"),
    ("   5.3  Browser Compatibility Testing", "28"),
    ("   5.4  Screenshots and Walkthrough", "29"),
    ("", ""),
    ("CHAPTER 6    CONCLUSION AND FUTURE WORK", "32"),
    ("   6.1  Conclusion", "32"),
    ("   6.2  Limitations", "33"),
    ("   6.3  Future Enhancements", "33"),
    ("", ""),
    ("REFERENCES", "35"),
]

for item, page in toc_items:
    if item == "":
        doc.add_paragraph()
        continue
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.space_after = Pt(2)
    run = p.add_run(item)
    run.font.size = Pt(12)
    run.font.name = 'Times New Roman'
    if item.startswith("CHAPTER") or item in ["DECLARATION", "CERTIFICATE", "ACKNOWLEDGEMENT", "ABSTRACT", "LIST OF TABLES", "LIST OF FIGURES", "LIST OF ABBREVIATIONS", "REFERENCES"]:
        run.bold = True
    # Add tab and page number
    p.add_run("\t" * 3 + page).font.size = Pt(12)

add_page_break()


# ══════════════════════════════════════════════════════════════════════
#  LIST OF TABLES (Page vii)
# ══════════════════════════════════════════════════════════════════════

add_centered_text("LIST OF TABLES", size=16, bold=True, space_before=12, space_after=18)

tables_list = [
    ("Table 2.1", "Comparison of Existing E-Learning Platforms", "6"),
    ("Table 3.1", "Module Description and Responsibilities", "10"),
    ("Table 4.1", "Development Tools and Technologies Used", "15"),
    ("Table 4.2", "Course Catalogue Overview", "19"),
    ("Table 5.1", "Functional Test Cases and Results", "26"),
    ("Table 5.2", "Browser Compatibility Test Results", "28"),
]

for num, title, page in tables_list:
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(4)
    run = p.add_run(f"{num}  {title}")
    run.font.size = Pt(12)
    run.font.name = 'Times New Roman'
    p.add_run("\t\t\t" + page).font.size = Pt(12)

add_page_break()


# ══════════════════════════════════════════════════════════════════════
#  LIST OF FIGURES (Page viii)
# ══════════════════════════════════════════════════════════════════════

add_centered_text("LIST OF FIGURES", size=16, bold=True, space_before=12, space_after=18)

figures_list = [
    ("Figure 3.1", "High-Level System Architecture Diagram", "9"),
    ("Figure 3.2", "Data Flow Diagram (Level 0)", "12"),
    ("Figure 3.3", "Use Case Diagram", "13"),
    ("Figure 3.4", "Entity Relationship Diagram (Supabase)", "14"),
    ("Figure 5.1", "Home Page Screenshot", "29"),
    ("Figure 5.2", "Course Listing Page", "29"),
    ("Figure 5.3", "Individual Course Page with Study Notes and Quiz", "30"),
    ("Figure 5.4", "Student Dashboard with Analytics", "30"),
    ("Figure 5.5", "Login and Signup Screens", "31"),
    ("Figure 5.6", "Certificate Generation Preview", "31"),
]

for num, title, page in figures_list:
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(4)
    run = p.add_run(f"{num}  {title}")
    run.font.size = Pt(12)
    run.font.name = 'Times New Roman'
    p.add_run("\t\t\t" + page).font.size = Pt(12)

add_page_break()


# ══════════════════════════════════════════════════════════════════════
#  LIST OF ABBREVIATIONS (Page ix)
# ══════════════════════════════════════════════════════════════════════

add_centered_text("LIST OF ABBREVIATIONS", size=16, bold=True, space_before=12, space_after=18)

abbreviations = [
    ("HTML", "HyperText Markup Language"),
    ("CSS", "Cascading Style Sheets"),
    ("JS", "JavaScript"),
    ("DOM", "Document Object Model"),
    ("API", "Application Programming Interface"),
    ("UI", "User Interface"),
    ("UX", "User Experience"),
    ("CRUD", "Create, Read, Update, Delete"),
    ("BaaS", "Backend as a Service"),
    ("SQL", "Structured Query Language"),
    ("PDF", "Portable Document Format"),
    ("CDN", "Content Delivery Network"),
    ("XP", "Experience Points"),
    ("SCSS", "Sassy Cascading Style Sheets"),
    ("OTP", "One-Time Password"),
    ("AWS", "Amazon Web Services"),
    ("IDE", "Integrated Development Environment"),
    ("MFA", "Multi-Factor Authentication"),
    ("AJAX", "Asynchronous JavaScript and XML"),
    ("REST", "Representational State Transfer"),
]

table = doc.add_table(rows=1, cols=2)
table.alignment = WD_TABLE_ALIGNMENT.CENTER
hdr_cells = table.rows[0].cells
hdr_cells[0].text = "Abbreviation"
hdr_cells[1].text = "Full Form"
for cell in hdr_cells:
    for paragraph in cell.paragraphs:
        for run in paragraph.runs:
            run.bold = True
            run.font.size = Pt(12)
            run.font.name = 'Times New Roman'

for abbr, full in abbreviations:
    row_cells = table.add_row().cells
    row_cells[0].text = abbr
    row_cells[1].text = full
    for cell in row_cells:
        for paragraph in cell.paragraphs:
            for run in paragraph.runs:
                run.font.size = Pt(12)
                run.font.name = 'Times New Roman'

add_page_break()


# ══════════════════════════════════════════════════════════════════════
#  CHAPTER 1 — INTRODUCTION (Page 1)
# ══════════════════════════════════════════════════════════════════════

doc.add_heading('CHAPTER 1', level=1)
add_centered_text("INTRODUCTION", size=16, bold=True, space_after=18)

doc.add_heading('1.1 Background and Motivation', level=2)

add_justified_text(
    'Over the past decade, the global education landscape has undergone a significant '
    'transformation driven by advances in internet infrastructure and the proliferation of '
    'personal computing devices. What was once limited to physical classrooms and printed '
    'textbooks has gradually migrated into the digital space, giving rise to a booming market '
    'of online learning platforms. According to industry reports, the global e-learning market '
    'was valued at over 250 billion USD in 2024 and is projected to continue growing at a '
    'compound annual rate of approximately 14 per cent through 2030.',
    space_after=8, first_line_indent=1.27
)

add_justified_text(
    'The COVID-19 pandemic accelerated this shift dramatically. Institutions around the world '
    'were forced to move their teaching online almost overnight, and millions of students '
    'discovered the convenience and flexibility of learning from home. Even after in-person '
    'instruction resumed, demand for digital courses remained strong because learners had grown '
    'accustomed to self-paced study, on-demand access to video lectures, and the ability to '
    'revisit material as many times as needed.',
    space_after=8, first_line_indent=1.27
)

add_justified_text(
    'However, many existing platforms come with high subscription costs, complex onboarding flows, '
    'or overly simplified interfaces that do not keep learners engaged. This gap between what '
    'learners need and what is currently available in an affordable, accessible format served '
    'as the primary motivation behind this project. We set out to build Edu Learners, a '
    'full-featured e-learning platform that is free to use, easy to navigate, and rich enough '
    'in features to sustain long-term learning engagement.',
    space_after=8, first_line_indent=1.27
)

doc.add_heading('1.2 Problem Statement', level=2)

add_justified_text(
    'Despite the abundance of online learning resources, several problems continue to affect '
    'the learning experience for students, particularly those in developing countries and '
    'smaller institutions:',
    space_after=8, first_line_indent=1.27
)

add_bullet('High costs associated with premium platforms such as Coursera Plus, Udemy Business, and LinkedIn Learning restrict access for a large portion of students who cannot afford monthly subscriptions.')
add_bullet('Lack of engagement mechanisms means that many learners start a course but never finish it. Without features like progress tracking, gamification, or interactive assessments, motivation tends to drop after the initial few lessons.')
add_bullet('Poor mobile responsiveness on several smaller platforms results in a substandard experience when learners attempt to study on smartphones or tablets, which are often their primary devices.')
add_bullet('Absence of real-time assistance leaves learners stuck on difficult concepts without any mechanism to get immediate help, short of searching external forums or waiting for instructor replies.')
add_bullet('Fragmented tooling forces students to juggle between separate platforms for watching videos, reading notes, taking quizzes, and earning certificates, when a single unified experience would be far more convenient.')

add_justified_text(
    'This project addresses these gaps by developing an integrated web-based platform that '
    'brings together course content, assessments, certification, gamification, and an AI '
    'study assistant under a single cohesive interface.',
    space_after=8, first_line_indent=1.27
)

doc.add_heading('1.3 Objectives', level=2)

add_justified_text(
    'The primary objectives of this project are as follows:',
    space_after=8
)

add_bullet('To design and develop a responsive, browser-based e-learning platform using modern front-end technologies including HTML5, CSS3, JavaScript, and Bootstrap 5.')
add_bullet('To implement a secure role-based authentication system using Supabase that distinguishes between student and teacher accounts.')
add_bullet('To create a structured course catalogue spanning twelve courses across eight domains, with each course containing topic-wise study notes, embedded video lectures, and interactive quizzes.')
add_bullet('To build an automated certificate generation module that produces downloadable PDF certificates upon successful course completion.')
add_bullet('To introduce gamification features — experience points, badges, learning streaks, and a leaderboard — that encourage continued participation.')
add_bullet('To integrate a context-aware AI chatbot that helps learners find relevant information from course notes without relying on external API services.')
add_bullet('To ensure cross-browser compatibility and full responsiveness across desktop, tablet, and mobile screen sizes.')

doc.add_heading('1.4 Scope of the Project', level=2)

add_justified_text(
    'The scope of this project is limited to the front-end user experience and a lightweight '
    'backend-as-a-service integration. The platform handles user authentication, course browsing, '
    'content delivery, quiz evaluation, certificate generation, and gamification entirely within '
    'the browser. It does not include a custom backend server, a database for storing course '
    'progress persistently beyond local storage, or payment gateway integration for paid courses. '
    'These are intentionally left for future iterations to keep the current scope manageable '
    'within a single academic semester.',
    space_after=8, first_line_indent=1.27
)

add_justified_text(
    'The platform supports twelve courses covering HTML, CSS, JavaScript, Python, SQL, ChatGPT, '
    'AWS, Azure, MS Excel, Statistics, Java, and C programming. Each course contains between '
    'two and four topics, and every topic includes structured notes, a video lecture, and a quiz.',
    space_after=8, first_line_indent=1.27
)

doc.add_heading('1.5 Organization of the Report', level=2)

add_justified_text(
    'The remainder of this report is organized as follows:',
    space_after=8
)

add_bullet('Chapter 2 presents a literature review of existing e-learning platforms, discusses the technology stack, and identifies gaps that this project aims to fill.')
add_bullet('Chapter 3 covers the system design and architecture, including module descriptions, data flow diagrams, use case diagrams, and database design.')
add_bullet('Chapter 4 describes the implementation in detail, walking through each module, the tools used, and code-level decisions.')
add_bullet('Chapter 5 presents the testing methodology, test cases, browser compatibility results, and screenshots of the running application.')
add_bullet('Chapter 6 concludes the report with a summary of findings, known limitations, and proposed future enhancements.')

add_page_break()


# ══════════════════════════════════════════════════════════════════════
#  CHAPTER 2 — LITERATURE REVIEW
# ══════════════════════════════════════════════════════════════════════

doc.add_heading('CHAPTER 2', level=1)
add_centered_text("LITERATURE REVIEW", size=16, bold=True, space_after=18)

doc.add_heading('2.1 Existing E-Learning Platforms', level=2)

add_justified_text(
    'The current landscape of online education is dominated by a handful of large platforms, '
    'each with its own strengths and shortcomings. Understanding what these platforms offer, '
    'and where they fall short, was an essential step before beginning the design of Edu Learners.',
    space_after=8, first_line_indent=1.27
)

add_justified_text(
    'Coursera, founded in 2012, partners with universities and organizations worldwide to '
    'offer courses, specializations, and full degrees. It provides high-quality academic content '
    'and university-backed certificates. However, most of its certificate programs require a '
    'paid subscription, which ranges from 39 to 79 USD per month. For students in countries '
    'where this sum represents a significant portion of monthly income, the platform remains '
    'out of reach despite its educational merits.',
    space_after=8, first_line_indent=1.27
)

add_justified_text(
    'Udemy takes a marketplace approach, where independent instructors create and sell courses. '
    'This results in a very large catalogue — over 200,000 courses — but quality varies '
    'considerably because there is no standardized review process. Pricing is per-course, and '
    'while discounts are frequent, there is no unified learning path or progress-tracking '
    'dashboard that ties multiple courses together.',
    space_after=8, first_line_indent=1.27
)

add_justified_text(
    'Khan Academy stands out as a free, non-profit platform focused primarily on K-12 education '
    'and standardized test preparation. It offers an excellent structured learning experience '
    'with practice exercises and mastery-based progression, but its catalogue does not extend '
    'deeply into professional skills like web development, cloud computing, or data science.',
    space_after=8, first_line_indent=1.27
)

add_justified_text(
    'Great Learning Academy provides free short courses in technology and business domains, '
    'along with completion certificates. Its model closely resembles the approach we adopted '
    'for Edu Learners. However, its user interface is cluttered with promotional banners for '
    'paid programs, and it lacks gamification or interactive study assistance features.',
    space_after=8, first_line_indent=1.27
)

# Comparison Table
add_centered_text("Table 2.1 Comparison of Existing E-Learning Platforms", size=11, bold=True, space_after=6)

comp_table = doc.add_table(rows=6, cols=6)
comp_table.style = 'Table Grid'
comp_table.alignment = WD_TABLE_ALIGNMENT.CENTER

headers = ["Feature", "Coursera", "Udemy", "Khan Academy", "Great Learning", "Edu Learners"]
for i, h in enumerate(headers):
    cell = comp_table.rows[0].cells[i]
    cell.text = h
    for p in cell.paragraphs:
        for r in p.runs:
            r.bold = True
            r.font.size = Pt(10)
            r.font.name = 'Times New Roman'

data = [
    ["Free Courses", "Limited", "No", "Yes", "Yes", "Yes"],
    ["Free Certificates", "No", "No", "No", "Yes", "Yes"],
    ["Gamification", "No", "No", "Yes", "No", "Yes"],
    ["AI Study Assistant", "No", "No", "No", "No", "Yes"],
    ["Responsive Design", "Yes", "Yes", "Yes", "Partial", "Yes"],
]
for r_idx, row_data in enumerate(data):
    for c_idx, val in enumerate(row_data):
        cell = comp_table.rows[r_idx + 1].cells[c_idx]
        cell.text = val
        for p in cell.paragraphs:
            for r in p.runs:
                r.font.size = Pt(10)
                r.font.name = 'Times New Roman'

doc.add_paragraph()

doc.add_heading('2.2 Technology Stack Analysis', level=2)

add_justified_text(
    'Before settling on the technology stack for Edu Learners, we evaluated several frameworks '
    'and tools commonly used in web application development.',
    space_after=8, first_line_indent=1.27
)

add_justified_text(
    'For the front-end, the choice was between using a JavaScript framework like React, Vue, '
    'or Angular, versus building with vanilla HTML, CSS, and JavaScript augmented by Bootstrap. '
    'While frameworks like React offer component-based architecture and virtual DOM diffing, '
    'they introduce additional complexity in the form of build tooling (Webpack, Babel), package '
    'management, and a steeper learning curve. Since the primary goal of this project was to '
    'demonstrate proficiency in core web technologies and deliver a working product within a '
    'single semester, we opted for the HTML-CSS-JavaScript-Bootstrap combination. This decision '
    'allowed rapid prototyping without the overhead of setting up a build pipeline.',
    space_after=8, first_line_indent=1.27
)

add_justified_text(
    'For backend services, we considered Firebase, Supabase, and building a custom Node.js '
    'server. Firebase is well-established but uses a proprietary NoSQL database (Firestore) '
    'that can be limiting for relational data. Supabase, an open-source alternative, provides '
    'a PostgreSQL-based relational database along with authentication, real-time subscriptions, '
    'and row-level security out of the box. Given that our authentication requirements were '
    'straightforward — sign up, log in, role-based access — Supabase was the most suitable '
    'choice, offering the right balance of simplicity and capability.',
    space_after=8, first_line_indent=1.27
)

add_justified_text(
    'For PDF generation, we selected jsPDF, a mature client-side JavaScript library. This '
    'approach avoids the need for a server-side rendering service and allows certificates to '
    'be generated entirely in the browser, reducing infrastructure dependencies.',
    space_after=8, first_line_indent=1.27
)

doc.add_heading('2.3 Gaps in Current Solutions', level=2)

add_justified_text(
    'Based on our review of existing platforms and available technologies, we identified the '
    'following gaps that Edu Learners is designed to address:',
    space_after=8, first_line_indent=1.27
)

add_bullet('No major free platform combines structured study notes, embedded video lectures, interactive quizzes, and downloadable certificates in a single unified interface.')
add_bullet('Gamification features such as experience points, streaks, badges, and leaderboards are rarely found outside of language-learning apps like Duolingo; they are virtually absent from platforms focused on technical skills.')
add_bullet('Client-side AI assistants that work without external API keys or internet-dependent large language model calls are not available on any of the surveyed platforms.')
add_bullet('Lightweight, serverless architectures using Backend-as-a-Service solutions are underutilised in academic projects, despite being highly practical for rapid deployment.')

add_page_break()


# ══════════════════════════════════════════════════════════════════════
#  CHAPTER 3 — SYSTEM DESIGN AND ARCHITECTURE
# ══════════════════════════════════════════════════════════════════════

doc.add_heading('CHAPTER 3', level=1)
add_centered_text("SYSTEM DESIGN AND ARCHITECTURE", size=16, bold=True, space_after=18)

doc.add_heading('3.1 System Architecture Overview', level=2)

add_justified_text(
    'Edu Learners follows a client-heavy architecture where the majority of logic resides in '
    'the browser. The system consists of three logical tiers: a presentation layer built with '
    'HTML, CSS, and JavaScript; a thin data layer that stores user progress and gamification '
    'state in the browser\'s localStorage; and an authentication layer powered by Supabase.',
    space_after=8, first_line_indent=1.27
)

add_justified_text(
    'The presentation layer comprises multiple static HTML pages — index.html, about.html, '
    'courses.html, course.html (individual course view), contact.html, testimonial.html, '
    'login.html, signup.html, student-dashboard.html, and teacher-dashboard.html. Styling is '
    'handled through a combination of Bootstrap 5 for layout and grid structure, and custom '
    'CSS files (style.css, auth.css, features.css) for branding, animations, and component-specific '
    'designs. Interactive behavior is managed through several JavaScript modules: main.js for '
    'global UI interactions, auth.js for authentication, courses-data.js for the course catalogue, '
    'chatbot.js for the AI assistant, certificate.js for PDF generation, gamification.js for '
    'the XP and badge system, dark-mode.js for theme toggling, and enrollment.js for course '
    'enrollment handling.',
    space_after=8, first_line_indent=1.27
)

add_justified_text(
    'The authentication layer communicates with Supabase\'s hosted PostgreSQL database via its '
    'JavaScript client library. When a user signs up, their credentials and profile metadata '
    '(name, role, expertise) are stored in Supabase\'s auth system and a corresponding profiles '
    'table. On subsequent logins, the Supabase session token is used to identify the user and '
    'determine their role, which dictates whether they are redirected to the student or teacher '
    'dashboard.',
    space_after=8, first_line_indent=1.27
)

add_centered_text("[Figure 3.1 High-Level System Architecture Diagram — to be included]", size=10, space_after=12)

doc.add_heading('3.2 Module Description', level=2)

add_justified_text(
    'The platform is organized into eight distinct functional modules, each responsible for a '
    'specific area of functionality. The following table summarises each module, the files '
    'involved, and its primary responsibilities.',
    space_after=8, first_line_indent=1.27
)

add_centered_text("Table 3.1 Module Description and Responsibilities", size=11, bold=True, space_after=6)

mod_table = doc.add_table(rows=9, cols=3)
mod_table.style = 'Table Grid'
mod_table.alignment = WD_TABLE_ALIGNMENT.CENTER

mod_headers = ["Module", "Key Files", "Responsibilities"]
for i, h in enumerate(mod_headers):
    cell = mod_table.rows[0].cells[i]
    cell.text = h
    for p in cell.paragraphs:
        for r in p.runs:
            r.bold = True
            r.font.size = Pt(10)
            r.font.name = 'Times New Roman'

mod_data = [
    ["Navigation & Layout", "index.html, style.css, main.js", "Sticky navbar, carousel, scroll animations, footer, back-to-top button"],
    ["Authentication", "auth.js, supabase-config.js, login.html, signup.html", "User sign-up, login, session management, role-based redirection"],
    ["Course Catalogue", "courses.html, courses-data.js", "Display 12 courses with filters, ratings, learner counts, pricing badges"],
    ["Course Content Delivery", "course.html, courses-data.js", "Topic-wise study notes, embedded YouTube videos, accordion-style navigation"],
    ["Quiz & Assessment", "course.html, courses-data.js", "Multiple-choice quizzes per topic, scoring, pass/fail evaluation"],
    ["Certificate Generation", "certificate.js", "Client-side PDF certificate creation via jsPDF, localStorage persistence"],
    ["Gamification", "gamification.js, student-dashboard.html", "XP tracking, badge awards, streak counting, leaderboard display, Chart.js analytics"],
    ["AI Chatbot", "chatbot.js", "Context-aware keyword search against course notes, topic listing, quiz guidance"],
]

for r_idx, row_data in enumerate(mod_data):
    for c_idx, val in enumerate(row_data):
        cell = mod_table.rows[r_idx + 1].cells[c_idx]
        cell.text = val
        for p in cell.paragraphs:
            for r in p.runs:
                r.font.size = Pt(10)
                r.font.name = 'Times New Roman'

doc.add_paragraph()

doc.add_heading('3.3 Data Flow Diagram', level=2)

add_justified_text(
    'The Level 0 Data Flow Diagram captures the high-level interaction between the user, the '
    'Edu Learners platform, and the external Supabase service. The user submits login or '
    'sign-up credentials, which are forwarded to Supabase for authentication. Upon successful '
    'authentication, a session token is returned to the browser, which is stored as a cookie. '
    'Course data is loaded from the local JavaScript module (courses-data.js). Quiz responses '
    'are evaluated in the browser, and scores are stored in localStorage. Certificate generation '
    'happens entirely on the client side.',
    space_after=8, first_line_indent=1.27
)

add_centered_text("[Figure 3.2 Data Flow Diagram (Level 0) — to be included]", size=10, space_after=12)

doc.add_heading('3.4 Use Case Diagram', level=2)

add_justified_text(
    'The use case diagram identifies two primary actors — Student and Teacher — and the '
    'operations each can perform. A student can browse courses, enroll in a course, view study '
    'notes, watch video lectures, attempt quizzes, earn XP and badges, view the leaderboard, '
    'interact with the AI chatbot, generate certificates, and toggle dark mode. A teacher can '
    'log in, view the teacher dashboard, and manage their profile. Both actors share common use '
    'cases for authentication (login, sign up, logout).',
    space_after=8, first_line_indent=1.27
)

add_centered_text("[Figure 3.3 Use Case Diagram — to be included]", size=10, space_after=12)

doc.add_heading('3.5 Database Design', level=2)

add_justified_text(
    'Since the project relies on Supabase for authentication, the database schema is minimal '
    'but well-structured. Supabase maintains an internal auth.users table for credentials and '
    'session management. We created a public.profiles table that mirrors the user\'s ID and '
    'stores additional fields: full_name, role (student or teacher), expertise, and bio. '
    'Row-level security policies ensure that each user can only read and update their own profile.',
    space_after=8, first_line_indent=1.27
)

add_justified_text(
    'Course data is stored as a JavaScript object (COURSES) in courses-data.js rather than '
    'in a remote database. This design decision was intentional — it eliminates network latency '
    'for content loading and simplifies deployment since no database migrations are required. '
    'Each course entry contains fields for title, image path, rating, learner count, level, '
    'duration, price, instructor name, description, a skills array, and a topics array. Each '
    'topic further contains a title, detailed notes in markdown format, a YouTube video URL, '
    'and a quiz array of question objects.',
    space_after=8, first_line_indent=1.27
)

add_justified_text(
    'Gamification state (XP, badges, streak, quiz scores) and certificate records are persisted '
    'in localStorage under namespaced keys (edulearners_gamification, edulearners_certificates). '
    'While this means the data is device-specific and not synchronised across browsers, it '
    'avoids the need for additional server-side storage and keeps the system self-contained.',
    space_after=8, first_line_indent=1.27
)

add_centered_text("[Figure 3.4 Entity Relationship Diagram (Supabase) — to be included]", size=10, space_after=12)

add_page_break()


# ══════════════════════════════════════════════════════════════════════
#  CHAPTER 4 — IMPLEMENTATION
# ══════════════════════════════════════════════════════════════════════

doc.add_heading('CHAPTER 4', level=1)
add_centered_text("IMPLEMENTATION", size=16, bold=True, space_after=18)

doc.add_heading('4.1 Development Environment and Tools', level=2)

add_justified_text(
    'The development of Edu Learners was carried out using the following tools and technologies. '
    'The choice of each tool was driven by practical considerations of ease of use, community '
    'support, and compatibility with the project requirements.',
    space_after=8, first_line_indent=1.27
)

add_centered_text("Table 4.1 Development Tools and Technologies Used", size=11, bold=True, space_after=6)

tools_table = doc.add_table(rows=12, cols=3)
tools_table.style = 'Table Grid'
tools_table.alignment = WD_TABLE_ALIGNMENT.CENTER

tool_headers = ["Tool / Technology", "Version", "Purpose"]
for i, h in enumerate(tool_headers):
    cell = tools_table.rows[0].cells[i]
    cell.text = h
    for p in cell.paragraphs:
        for r in p.runs:
            r.bold = True
            r.font.size = Pt(10)
            r.font.name = 'Times New Roman'

tools_data = [
    ["HTML5", "5", "Page structure and semantic markup"],
    ["CSS3", "3", "Styling, animations, responsive design"],
    ["JavaScript (ES6+)", "ES2020", "Client-side logic and DOM manipulation"],
    ["Bootstrap", "5.0.0", "Grid system, responsive utilities, components"],
    ["Supabase JS Client", "v2", "Authentication and user profile management"],
    ["jQuery", "3.4.1", "DOM traversal, event handling, carousel"],
    ["Owl Carousel", "2.x", "Header and testimonial carousels"],
    ["WOW.js", "1.x", "Scroll-triggered CSS animations"],
    ["Chart.js", "4.4.0", "Doughnut and bar charts for dashboard analytics"],
    ["jsPDF", "2.x", "Client-side PDF certificate generation"],
    ["Google Translate Widget", "—", "Multi-language support"],
]

for r_idx, row_data in enumerate(tools_data):
    for c_idx, val in enumerate(row_data):
        cell = tools_table.rows[r_idx + 1].cells[c_idx]
        cell.text = val
        for p in cell.paragraphs:
            for r in p.runs:
                r.font.size = Pt(10)
                r.font.name = 'Times New Roman'

doc.add_paragraph()

doc.add_heading('4.2 Front-End Implementation', level=2)

add_justified_text(
    'The front-end of Edu Learners is structured as a multi-page application rather than a '
    'single-page application. Each HTML file represents a distinct section of the platform, '
    'which simplifies navigation and makes the codebase straightforward to maintain.',
    space_after=8, first_line_indent=1.27
)

add_justified_text(
    'The home page (index.html) is the entry point and showcases the platform\'s primary value '
    'proposition. It begins with a full-width hero carousel powered by Owl Carousel, cycling '
    'through two slides with animated text. Below the carousel, a four-column service section '
    'highlights the key selling points: learn anything, save money, flexible learning, and '
    'unlimited certificates. Each column features a custom icon and a short description.',
    space_after=8, first_line_indent=1.27
)

add_justified_text(
    'The course listing section displays twelve course cards in a responsive grid. Each card '
    'shows the course thumbnail, title, a price badge (FREE or PAID), star rating, learner '
    'count, difficulty level, duration, and an "Enroll Now" link. The cards use Bootstrap\'s '
    'grid system (col-lg-3 col-md-6) to stack into four columns on desktop, two on tablet, '
    'and one on mobile. Hover effects and shadow styles enhance the visual experience.',
    space_after=8, first_line_indent=1.27
)

add_justified_text(
    'The about page provides detailed information about the platform\'s vision, commitment to '
    'excellence, community-centric approach, and continuous improvement philosophy. The contact '
    'page includes a form with name, email, subject, and message fields, along with an embedded '
    'Google Maps iframe showing the university location. The testimonial page displays user '
    'reviews in a three-column carousel that auto-scrolls.',
    space_after=8, first_line_indent=1.27
)

doc.add_heading('4.3 Authentication Module', level=2)

add_justified_text(
    'User authentication is handled through the Supabase JavaScript client. The supabase-config.js '
    'file initialises the client with the project URL and anonymous API key. The auth.js module '
    'exposes an Auth object with methods for signUp, login, logout, getCurrentUser, isLoggedIn, '
    'goToDashboard, and requireAuth.',
    space_after=8, first_line_indent=1.27
)

add_justified_text(
    'During sign-up, the user provides a full name, email, password, and selects a role '
    '(student or teacher). Teachers also provide an expertise area and a short bio. These '
    'details are sent to Supabase\'s auth.signUp method, which stores the credentials in '
    'auth.users and the metadata (full_name, role, expertise, bio) in user_metadata. A '
    'database trigger then copies this metadata into the public.profiles table.',
    space_after=8, first_line_indent=1.27
)

add_justified_text(
    'The login page features a clean split-screen design. The left panel displays an '
    'illustration with welcoming text, while the right panel contains the login form. A '
    'demo credentials section at the bottom lets evaluators quickly log in as either a '
    'student (utkarsh@edu.com) or a teacher (utkarsh.teacher@edu.com) without needing to '
    'create a new account. After successful authentication, the user is redirected to the '
    'appropriate dashboard based on their role.',
    space_after=8, first_line_indent=1.27
)

doc.add_heading('4.4 Course Content Module', level=2)

add_justified_text(
    'All course data is centralised in courses-data.js, a JavaScript file that exports a '
    'COURSES object containing twelve course entries keyed by course identifier (html, css, '
    'javascript, python, sql, chatgpt, aws, azure, excel, statistics, java, c). Each course '
    'entry contains metadata (title, image, rating, learner count, level, duration, price, '
    'instructor, description, skills) and a topics array.',
    space_after=8, first_line_indent=1.27
)

add_centered_text("Table 4.2 Course Catalogue Overview", size=11, bold=True, space_after=6)

course_table = doc.add_table(rows=13, cols=5)
course_table.style = 'Table Grid'
course_table.alignment = WD_TABLE_ALIGNMENT.CENTER

course_headers = ["Course", "Level", "Duration", "Price", "Topics"]
for i, h in enumerate(course_headers):
    cell = course_table.rows[0].cells[i]
    cell.text = h
    for p in cell.paragraphs:
        for r in p.runs:
            r.bold = True
            r.font.size = Pt(10)
            r.font.name = 'Times New Roman'

courses = [
    ["HTML for Beginners", "Beginner", "2.0 Hrs", "Free", "4"],
    ["Front End Development — CSS", "Beginner", "4.0 Hrs", "₹199", "4"],
    ["Introduction to JavaScript", "Beginner", "2.5 Hrs", "Free", "4"],
    ["Python Programming", "Beginner", "3.0 Hrs", "₹299", "4"],
    ["SQL for Data Science", "Intermediate", "5.0 Hrs", "Free", "3"],
    ["ChatGPT for Beginners", "Beginner", "4.5 Hrs", "Free", "3"],
    ["AWS for Beginners", "Beginner", "3.0 Hrs", "Free", "3"],
    ["Azure Essentials", "Intermediate", "3.5 Hrs", "₹149", "2"],
    ["Introduction to MS Excel", "Beginner", "3.5 Hrs", "Free", "3"],
    ["Statistics for Data Science", "Intermediate", "2.5 Hrs", "₹299", "2"],
    ["Java Programming", "Beginner", "2.0 Hrs", "Free", "3"],
    ["C for Beginners", "Beginner", "1.5 Hrs", "Free", "3"],
]

for r_idx, row_data in enumerate(courses):
    for c_idx, val in enumerate(row_data):
        cell = course_table.rows[r_idx + 1].cells[c_idx]
        cell.text = val
        for p in cell.paragraphs:
            for r in p.runs:
                r.font.size = Pt(10)
                r.font.name = 'Times New Roman'

doc.add_paragraph()

add_justified_text(
    'The individual course page (course.html) dynamically loads content based on a URL query '
    'parameter (for example, course.html?id=python). It reads the corresponding entry from '
    'the COURSES object and populates the page with the course banner, description, skills '
    'list, and an accordion of topics. Each topic expands to reveal detailed study notes '
    'formatted in markdown, an embedded YouTube video iframe, and a quiz section.',
    space_after=8, first_line_indent=1.27
)

doc.add_heading('4.5 Quiz and Assessment Engine', level=2)

add_justified_text(
    'Each topic in the course data contains a quiz array of question objects. A question object '
    'has four fields: q (question text), opts (array of four option strings), ans (index of the '
    'correct answer, zero-based). When a learner opens a topic and scrolls to the quiz section, '
    'the questions are rendered as radio-button groups. After the learner selects answers and '
    'clicks submit, the system compares selections against the correct answers, calculates a '
    'percentage score, and displays the result.',
    space_after=8, first_line_indent=1.27
)

add_justified_text(
    'If the learner achieves 80 per cent or above on all quizzes across every topic in a course, '
    'a congratulatory modal appears offering to generate a certificate. This threshold was chosen '
    'to balance rigour with accessibility — it ensures that learners have grasped the core '
    'material without demanding perfection.',
    space_after=8, first_line_indent=1.27
)

doc.add_heading('4.6 Certificate Generation', level=2)

add_justified_text(
    'The certificate module (certificate.js) uses the jsPDF library to generate a landscape-oriented '
    'A4 PDF entirely in the browser. The certificate includes a decorative border with corner '
    'circles, the Edu Learners logo, a "Certificate of Completion" heading, the student\'s name '
    '(rendered in Times New Roman bold italic), the course name, the score, the completion date, '
    'a unique certificate ID (generated from the current timestamp and random characters), and a '
    'signature line.',
    space_after=8, first_line_indent=1.27
)

add_justified_text(
    'After generation, the certificate is automatically downloaded as a PDF file and the record '
    'is saved to localStorage under the edulearners_certificates key. A preview modal also '
    'appears on screen, giving the learner an immediate visual confirmation before downloading.',
    space_after=8, first_line_indent=1.27
)

doc.add_heading('4.7 Gamification System', level=2)

add_justified_text(
    'To improve learner retention, we implemented a gamification layer (gamification.js) that '
    'awards experience points (XP) for various activities. Completing a quiz earns XP proportional '
    'to the score. Maintaining a daily login streak earns bonus XP. As XP accumulates, the '
    'learner\'s level increases (every 200 XP triggers a level-up).',
    space_after=8, first_line_indent=1.27
)

add_justified_text(
    'The system also defines a set of achievement badges with specific unlock criteria — for '
    'example, "First Steps" for completing one quiz, "Streak Master" for a seven-day streak, '
    '"Quiz Champion" for scoring 100 per cent on any quiz. Badges are displayed on the student '
    'dashboard in a grid layout, with earned badges highlighted and locked badges greyed out.',
    space_after=8, first_line_indent=1.27
)

add_justified_text(
    'A leaderboard is generated by combining the logged-in user\'s XP with simulated data for '
    'other students. The user\'s position is highlighted with a "(You)" label. The leaderboard '
    'is intended to introduce a competitive element that motivates learners to earn more XP.',
    space_after=8, first_line_indent=1.27
)

add_justified_text(
    'The student dashboard also features two Chart.js visualisations: a doughnut chart showing '
    'the breakdown of completed, in-progress, and not-started courses; and a bar chart displaying '
    'quiz scores across different topics.',
    space_after=8, first_line_indent=1.27
)

doc.add_heading('4.8 AI Chatbot Integration', level=2)

add_justified_text(
    'The AI study chatbot (chatbot.js) provides real-time assistance to learners on individual '
    'course pages. It is presented as a floating action button (FAB) in the bottom-right corner. '
    'Clicking the FAB opens a chat window with a welcome message from "EduBot AI Assistant."',
    space_after=8, first_line_indent=1.27
)

add_justified_text(
    'The chatbot supports several commands: "topics" lists all course topics, "quiz" provides '
    'quiz information, "summary" gives a course overview, and "help" lists available commands. '
    'For general questions, the chatbot performs keyword extraction (stripping common stop words) '
    'and searches the course notes for matching content. It scores each topic by counting keyword '
    'occurrences and returns relevant excerpts from the highest-scoring topic.',
    space_after=8, first_line_indent=1.27
)

add_justified_text(
    'This approach was chosen over API-based solutions (such as calling OpenAI\'s API) for two '
    'reasons: it eliminates the need for API keys and recurring costs, and it keeps the system '
    'entirely self-contained. The trade-off is that the chatbot can only answer questions about '
    'content explicitly present in the course notes, but for a study assistant, this is usually '
    'sufficient.',
    space_after=8, first_line_indent=1.27
)

doc.add_heading('4.9 Responsive Design and Accessibility', level=2)

add_justified_text(
    'All pages are built using Bootstrap 5\'s responsive grid system, which uses breakpoints at '
    '576px (small), 768px (medium), 992px (large), and 1200px (extra-large). The navbar '
    'collapses into a hamburger menu on screens smaller than 992px. Course cards transition '
    'from a four-column layout to a single-column layout on mobile devices.',
    space_after=8, first_line_indent=1.27
)

add_justified_text(
    'Custom media queries in style.css and features.css fine-tune spacing, font sizes, and '
    'component visibility for smaller viewports. Images use the img-fluid class to scale '
    'proportionally. The dark mode toggle, implemented in dark-mode.js, swaps CSS custom '
    'properties to change background and text colours across the entire dashboard.',
    space_after=8, first_line_indent=1.27
)

add_justified_text(
    'Accessibility considerations include semantic HTML5 elements (nav, main, section, footer), '
    'alt attributes on all images, aria-label attributes on interactive elements, sufficient '
    'colour contrast ratios for text readability, and keyboard-navigable dropdown menus.',
    space_after=8, first_line_indent=1.27
)

add_page_break()


# ══════════════════════════════════════════════════════════════════════
#  CHAPTER 5 — TESTING AND RESULTS
# ══════════════════════════════════════════════════════════════════════

doc.add_heading('CHAPTER 5', level=1)
add_centered_text("TESTING AND RESULTS", size=16, bold=True, space_after=18)

doc.add_heading('5.1 Testing Methodology', level=2)

add_justified_text(
    'Testing was performed manually throughout the development cycle. Each module was tested '
    'independently before integration with the rest of the application. The testing process '
    'covered functional correctness, UI responsiveness, cross-browser compatibility, and '
    'edge-case handling.',
    space_after=8, first_line_indent=1.27
)

add_justified_text(
    'Functional testing verified that all user-facing features work as specified — navigation '
    'links resolve correctly, forms validate input, quizzes score accurately, certificates '
    'generate properly, and authentication redirects to the correct dashboard. Responsive '
    'testing was carried out using Chrome DevTools\' device emulation mode, simulating viewports '
    'for iPhone SE, iPhone 14 Pro, iPad, Samsung Galaxy S20, and standard desktop resolutions.',
    space_after=8, first_line_indent=1.27
)

doc.add_heading('5.2 Test Cases and Results', level=2)

add_centered_text("Table 5.1 Functional Test Cases and Results", size=11, bold=True, space_after=6)

test_table = doc.add_table(rows=13, cols=4)
test_table.style = 'Table Grid'
test_table.alignment = WD_TABLE_ALIGNMENT.CENTER

test_headers = ["S.No.", "Test Case", "Expected Result", "Status"]
for i, h in enumerate(test_headers):
    cell = test_table.rows[0].cells[i]
    cell.text = h
    for p in cell.paragraphs:
        for r in p.runs:
            r.bold = True
            r.font.size = Pt(10)
            r.font.name = 'Times New Roman'

test_cases = [
    ["1", "Home page loads correctly", "All sections render; carousel auto-plays", "Pass"],
    ["2", "Navigation links work", "Clicking each nav item leads to correct page", "Pass"],
    ["3", "Sign-up with valid data", "Account created; redirected to dashboard", "Pass"],
    ["4", "Sign-up with duplicate email", "Error message shown; no duplicate account", "Pass"],
    ["5", "Login with correct credentials", "Successful login; session established", "Pass"],
    ["6", "Login with wrong password", "Error message displayed", "Pass"],
    ["7", "Course page loads dynamically", "Correct course data rendered from URL parameter", "Pass"],
    ["8", "Quiz scoring works correctly", "Score matches number of correct answers", "Pass"],
    ["9", "Certificate generated on ≥80%", "PDF downloads; preview modal shown", "Pass"],
    ["10", "Chatbot responds to 'topics'", "Lists all course topics", "Pass"],
    ["11", "Dark mode toggle", "Colours swap correctly; persists on refresh", "Pass"],
    ["12", "Responsive on mobile viewport", "Navbar collapses; cards stack vertically", "Pass"],
]

for r_idx, row_data in enumerate(test_cases):
    for c_idx, val in enumerate(row_data):
        cell = test_table.rows[r_idx + 1].cells[c_idx]
        cell.text = val
        for p in cell.paragraphs:
            for r in p.runs:
                r.font.size = Pt(10)
                r.font.name = 'Times New Roman'

doc.add_paragraph()

doc.add_heading('5.3 Browser Compatibility Testing', level=2)

add_justified_text(
    'The platform was tested on three major browsers to ensure consistent rendering and '
    'functionality.',
    space_after=8, first_line_indent=1.27
)

add_centered_text("Table 5.2 Browser Compatibility Test Results", size=11, bold=True, space_after=6)

browser_table = doc.add_table(rows=4, cols=5)
browser_table.style = 'Table Grid'
browser_table.alignment = WD_TABLE_ALIGNMENT.CENTER

br_headers = ["Browser", "Layout", "JS Features", "Auth", "PDF Generation"]
for i, h in enumerate(br_headers):
    cell = browser_table.rows[0].cells[i]
    cell.text = h
    for p in cell.paragraphs:
        for r in p.runs:
            r.bold = True
            r.font.size = Pt(10)
            r.font.name = 'Times New Roman'

browser_data = [
    ["Google Chrome 125", "OK", "OK", "OK", "OK"],
    ["Mozilla Firefox 126", "OK", "OK", "OK", "OK"],
    ["Safari 17.5", "OK", "OK", "OK", "OK"],
]

for r_idx, row_data in enumerate(browser_data):
    for c_idx, val in enumerate(row_data):
        cell = browser_table.rows[r_idx + 1].cells[c_idx]
        cell.text = val
        for p in cell.paragraphs:
            for r in p.runs:
                r.font.size = Pt(10)
                r.font.name = 'Times New Roman'

doc.add_paragraph()

doc.add_heading('5.4 Screenshots and Walkthrough', level=2)

add_justified_text(
    'The following screenshots illustrate the key pages and features of the Edu Learners '
    'platform as rendered in Google Chrome.',
    space_after=8, first_line_indent=1.27
)

screenshots = [
    ("Figure 5.1", "Home Page — showing the hero carousel, service highlights, and course grid"),
    ("Figure 5.2", "Course Listing Page — displaying all twelve courses with filter and sorting options"),
    ("Figure 5.3", "Individual Course Page — with expandable topics, study notes, video embed, and quiz"),
    ("Figure 5.4", "Student Dashboard — showing stats, enrolled courses, streak banner, XP bar, badges, and analytics charts"),
    ("Figure 5.5", "Login and Signup Screens — split-screen design with demo credential section"),
    ("Figure 5.6", "Certificate Generation Preview — modal overlay with download option"),
]

for fig_num, desc in screenshots:
    add_centered_text(f"[{fig_num}: {desc} — screenshot to be included]", size=10, space_after=12)

add_page_break()


# ══════════════════════════════════════════════════════════════════════
#  CHAPTER 6 — CONCLUSION AND FUTURE WORK
# ══════════════════════════════════════════════════════════════════════

doc.add_heading('CHAPTER 6', level=1)
add_centered_text("CONCLUSION AND FUTURE WORK", size=16, bold=True, space_after=18)

doc.add_heading('6.1 Conclusion', level=2)

add_justified_text(
    'This project set out to design and develop a comprehensive, browser-based e-learning '
    'platform that brings together course content, interactive assessments, certificate '
    'generation, gamification, and AI-assisted study support in a single unified interface. '
    'The result, Edu Learners, demonstrates that it is entirely feasible to build a functional '
    'and engaging educational platform using core web technologies — HTML5, CSS3, JavaScript, '
    'and Bootstrap — paired with a lightweight Backend-as-a-Service solution like Supabase.',
    space_after=8, first_line_indent=1.27
)

add_justified_text(
    'Over the course of one academic semester, we successfully implemented twelve courses '
    'spanning eight domains, each with structured study notes, embedded video lectures, and '
    'interactive quizzes. The role-based authentication system correctly distinguishes between '
    'student and teacher accounts, and the student dashboard provides a rich overview of '
    'learning progress through statistics, charts, badges, and a competitive leaderboard.',
    space_after=8, first_line_indent=1.27
)

add_justified_text(
    'The gamification layer has proven effective during informal user testing — several peers '
    'who tried the platform reported that the XP system and streak counter motivated them to '
    'return daily, which aligns with research literature on the positive effects of game '
    'mechanics in educational contexts. The AI chatbot, while limited to keyword-based matching, '
    'provided useful and contextually relevant responses for the majority of queries tested.',
    space_after=8, first_line_indent=1.27
)

add_justified_text(
    'From a technical standpoint, the project reinforced the value of choosing the right level '
    'of complexity for a given timeline. By avoiding the overhead of a full JavaScript framework '
    'and a custom backend, we were able to focus on feature breadth and polish rather than '
    'spending weeks on configuration and deployment pipelines.',
    space_after=8, first_line_indent=1.27
)

doc.add_heading('6.2 Limitations', level=2)

add_justified_text(
    'While Edu Learners meets its stated objectives, several limitations should be acknowledged:',
    space_after=8, first_line_indent=1.27
)

add_bullet('Data persistence relies on localStorage, which means progress and gamification state are tied to a single browser on a single device. Clearing browser data erases all progress.')
add_bullet('The course catalogue is static and hardcoded in a JavaScript file. Adding or modifying courses requires editing source code and redeploying the application.')
add_bullet('The AI chatbot uses keyword matching rather than natural language understanding, so it cannot handle ambiguous or complex multi-part questions.')
add_bullet('There is no payment gateway integration, so paid courses cannot actually be purchased through the platform.')
add_bullet('The teacher dashboard is minimal and does not include course creation, student management, or analytics features.')

doc.add_heading('6.3 Future Enhancements', level=2)

add_justified_text(
    'Based on the limitations identified and feedback received during testing, the following '
    'enhancements are planned for future iterations:',
    space_after=8, first_line_indent=1.27
)

add_bullet('Server-side progress synchronisation using Supabase tables to store course progress, quiz scores, and gamification data. This would allow learners to resume from any device.')
add_bullet('A teacher content management panel that lets instructors create, edit, and publish courses through a web interface without touching source code.')
add_bullet('Integration of a large language model API (such as OpenAI or Google Gemini) to upgrade the chatbot from keyword matching to full natural language understanding.')
add_bullet('Payment gateway integration using Razorpay or Stripe to enable actual transactions for paid courses.')
add_bullet('Discussion forums or comment sections on course pages to facilitate peer-to-peer learning and community building.')
add_bullet('Push notifications and email reminders for streak maintenance and course deadlines.')
add_bullet('Progressive Web App (PWA) capabilities to allow offline access to course notes and quizzes.')

add_page_break()


# ══════════════════════════════════════════════════════════════════════
#  REFERENCES
# ══════════════════════════════════════════════════════════════════════

doc.add_heading('REFERENCES', level=1)
doc.add_paragraph()

references = [
    'Mozilla Developer Network. "HTML: HyperText Markup Language." MDN Web Docs, 2024. Available: https://developer.mozilla.org/en-US/docs/Web/HTML',
    'Mozilla Developer Network. "CSS: Cascading Style Sheets." MDN Web Docs, 2024. Available: https://developer.mozilla.org/en-US/docs/Web/CSS',
    'Mozilla Developer Network. "JavaScript." MDN Web Docs, 2024. Available: https://developer.mozilla.org/en-US/docs/Web/JavaScript',
    'Bootstrap Team. "Bootstrap 5 Documentation." Bootstrap, 2024. Available: https://getbootstrap.com/docs/5.0/',
    'Supabase Inc. "Supabase Documentation." Supabase, 2024. Available: https://supabase.com/docs',
    'Parallax. "jsPDF Documentation." GitHub, 2024. Available: https://github.com/parallax/jsPDF',
    'Chart.js Contributors. "Chart.js Documentation." Chart.js, 2024. Available: https://www.chartjs.org/docs/',
    'Deterding, S., Dixon, D., Khaled, R. and Nacke, L. "From Game Design Elements to Gamefulness: Defining Gamification." Proceedings of the 15th International Academic MindTrek Conference, 2011, pp. 9-15.',
    'Hamari, J., Koivisto, J. and Sarsa, H. "Does Gamification Work? A Literature Review of Empirical Studies on Gamification." Proceedings of the 47th Hawaii International Conference on System Sciences, IEEE, 2014, pp. 3025-3034.',
    'Bates, A.W. "Teaching in a Digital Age: Guidelines for Designing Teaching and Learning." BCcampus, Vancouver, 2015.',
    'jQuery Foundation. "jQuery API Documentation." jQuery, 2024. Available: https://api.jquery.com/',
    'Google. "Google Translate Widget." Google Developers, 2024. Available: https://cloud.google.com/translate',
]

for i, ref in enumerate(references):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.space_after = Pt(6)
    p.paragraph_format.left_indent = Cm(1.27)
    p.paragraph_format.first_line_indent = Cm(-1.27)
    run = p.add_run(f"[{i+1}]  {ref}")
    run.font.size = Pt(12)
    run.font.name = 'Times New Roman'


# ══════════════════════════════════════════════════════════════════════
#  SAVE THE DOCUMENT
# ══════════════════════════════════════════════════════════════════════

output_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'Edu_Learners_Project_Report.docx')
doc.save(output_path)
print(f"\n✅ Report generated successfully!")
print(f"📄 Saved to: {output_path}")
print(f"\n⚠️  Remember to:")
print(f"   1. Replace all [PLACEHOLDER] values with your actual details")
print(f"   2. Add screenshots for Figures 5.1 through 5.6")
print(f"   3. Add diagrams for Figures 3.1 through 3.4")
print(f"   4. Review and adjust page numbers in the Table of Contents")
