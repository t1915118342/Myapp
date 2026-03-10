import streamlit as st
import pandas as pd
import plotly.graph_objects as go

# ── Page config ───────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Fengyuan Tian · Resume",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Custom CSS injection ───────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@400;600;700&family=DM+Mono:wght@300;400;500&family=Lato:wght@300;400;700&display=swap');

html, body, [class*="css"] {
    font-family: 'Lato', sans-serif;
    background-color: #0a0a0a;
    color: #e8e0d0;
}
#MainMenu, footer, header { visibility: hidden; }
.block-container { padding: 2.5rem 3rem 2rem; max-width: 1100px; }

[data-testid="stSidebar"] {
    background: #111111;
    border-right: 1px solid #2a2a2a;
}
[data-testid="stSidebar"] label {
    font-family: 'DM Mono', monospace !important;
    font-size: 0.72rem !important;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    color: #888 !important;
}

.name-banner {
    padding: 3rem 0 2rem;
    border-bottom: 1px solid #2a2a2a;
    margin-bottom: 2rem;
}
.name-banner h1 {
    font-family: 'Playfair Display', serif;
    font-size: 3.8rem;
    font-weight: 700;
    letter-spacing: -0.02em;
    color: #f0e8d8;
    line-height: 1.1;
    margin: 0;
}
.name-banner .tagline {
    font-family: 'DM Mono', monospace;
    font-size: 0.8rem;
    letter-spacing: 0.2em;
    text-transform: uppercase;
    color: #c9a84c;
    margin-top: 0.6rem;
}
.name-banner .contact-row {
    margin-top: 1.2rem;
    font-family: 'DM Mono', monospace;
    font-size: 0.75rem;
    color: #666;
    letter-spacing: 0.05em;
}
.name-banner .contact-row span { margin-right: 2rem; }
.name-banner .contact-row a { color: #c9a84c; text-decoration: none; }

.section-label {
    font-family: 'DM Mono', monospace;
    font-size: 0.65rem;
    letter-spacing: 0.3em;
    text-transform: uppercase;
    color: #c9a84c;
    margin-bottom: 0.4rem;
}
.section-title {
    font-family: 'Playfair Display', serif;
    font-size: 2rem;
    font-weight: 600;
    color: #f0e8d8;
    margin: 0 0 1.5rem;
    padding-bottom: 0.75rem;
    border-bottom: 1px solid #2a2a2a;
}

.job-card {
    background: #111;
    border: 1px solid #1e1e1e;
    border-left: 3px solid #c9a84c;
    border-radius: 4px;
    padding: 1.4rem 1.6rem;
    margin-bottom: 1rem;
}
.job-title {
    font-family: 'Playfair Display', serif;
    font-size: 1.15rem;
    color: #f0e8d8;
    font-weight: 600;
}
.job-meta {
    font-family: 'DM Mono', monospace;
    font-size: 0.72rem;
    color: #888;
    letter-spacing: 0.08em;
    margin: 0.35rem 0 0.75rem;
}
.job-desc { font-size: 0.9rem; color: #aaa; line-height: 1.7; }
.tag {
    display: inline-block;
    background: #1e1a12;
    border: 1px solid #3a3020;
    color: #c9a84c;
    font-family: 'DM Mono', monospace;
    font-size: 0.65rem;
    letter-spacing: 0.1em;
    padding: 2px 8px;
    border-radius: 2px;
    margin: 0.4rem 0.3rem 0 0;
}

.edu-card {
    background: #0f0f0f;
    border: 1px solid #1e1e1e;
    border-radius: 4px;
    padding: 1.2rem 1.5rem;
    margin-bottom: 0.8rem;
}
.edu-degree {
    font-family: 'Playfair Display', serif;
    font-size: 1.05rem;
    color: #f0e8d8;
}
.edu-school {
    font-family: 'DM Mono', monospace;
    font-size: 0.72rem;
    color: #c9a84c;
    margin-top: 0.2rem;
    letter-spacing: 0.08em;
}
.edu-year {
    font-family: 'DM Mono', monospace;
    font-size: 0.68rem;
    color: #555;
    float: right;
}

.about-text {
    font-size: 1.05rem;
    color: #bbb;
    line-height: 1.85;
    max-width: 780px;
}

.stat-row { display: flex; gap: 1rem; margin: 1.5rem 0; flex-wrap: wrap; }
.stat-box {
    background: #111;
    border: 1px solid #222;
    border-radius: 4px;
    padding: 1.1rem 1.4rem;
    min-width: 130px;
    flex: 1;
}
.stat-num {
    font-family: 'Playfair Display', serif;
    font-size: 2rem;
    color: #c9a84c;
    line-height: 1;
}
.stat-lbl {
    font-family: 'DM Mono', monospace;
    font-size: 0.65rem;
    letter-spacing: 0.15em;
    text-transform: uppercase;
    color: #555;
    margin-top: 0.3rem;
}

.cert-grid { display: flex; flex-wrap: wrap; gap: 0.6rem; margin-top: 0.5rem; }
.cert-pill {
    background: #111;
    border: 1px solid #2e2e2e;
    border-radius: 3px;
    padding: 0.5rem 1rem;
    font-family: 'DM Mono', monospace;
    font-size: 0.72rem;
    color: #999;
    letter-spacing: 0.06em;
}
.my-divider {
    border: none;
    border-top: 1px solid #1e1e1e;
    margin: 2.5rem 0;
}
.nav-label {
    font-family: 'Playfair Display', serif;
    font-size: 1.15rem;
    color: #f0e8d8;
    margin-bottom: 1.2rem;
}
</style>
""", unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════════════
# DATA
# ══════════════════════════════════════════════════════════════════════════════
EXPERIENCE = [
    {
        "title": "Data & Analytics Associate",
        "company": "TD Bank Group",
        "period": "2022 – 2024  ·  2 years",
        "years": 2,
        "desc": "Built credit-risk ML models using XGBoost and logistic regression, reducing false-positive rates by 18%. Designed and maintained automated ETL pipelines in Python and SQL serving 12M+ customer records. Presented model outputs to senior risk officers via Tableau dashboards.",
        "tags": ["Python", "SQL", "XGBoost", "Tableau", "Risk Modelling"],
    },
    {
        "title": "Technology Consultant",
        "company": "Deloitte Canada",
        "period": "2022 – 2022  ·  8 months",
        "years": 1,
        "desc": "Delivered a cloud-migration strategy for a major Canadian insurer, cutting infrastructure spend by 30%. Coordinated cross-functional teams across three time zones and authored the technical architecture document adopted by the client.",
        "tags": ["Cloud Strategy", "AWS", "Stakeholder Mgmt", "Architecture"],
    },
    {
        "title": "Software Engineering Intern",
        "company": "Shopify",
        "period": "2021 – 2021  ·  4 months",
        "years": 0,
        "desc": "Contributed to internal analytics tooling using Ruby on Rails and React. Improved dashboard load time by 40% through query optimisation and caching strategies.",
        "tags": ["Ruby on Rails", "React", "PostgreSQL", "Performance"],
    },
]

EDUCATION = [
    {
        "degree": "Master of Business Administration (MBA)",
        "school": "University of Toronto — Rotman School of Management",
        "year": "2024 – 2026",
        "note": "Concentration: Analytics & AI  ·  GPA 3.9 / 4.0",
    },
    {
        "degree": "B.Eng. Electrical Engineering",
        "school": "McGill University",
        "year": "2018 – 2022",
        "note": "GPA 3.7 / 4.0  ·  Dean's List",
    },
]

SKILLS = {
    "Python":               ("Technical", 92),
    "SQL / Databases":      ("Technical", 88),
    "Machine Learning":     ("Technical", 82),
    "LLM & GenAI":          ("Technical", 78),
    "Data Visualisation":   ("Technical", 80),
    "Financial Modelling":  ("Business",  85),
    "Strategy & Consulting":("Business",  82),
    "Project Management":   ("Business",  75),
    "Stakeholder Comms":    ("Business",  88),
    "Mandarin (Native)":    ("Language",  100),
    "English (Fluent)":     ("Language",  97),
    "French (Basic)":       ("Language",  52),
}

CERTS = [
    "AWS Certified ML – Specialty",
    "CFA Level I Candidate",
    "Google Data Analytics Certificate",
    "Deep Learning Specialisation (Coursera)",
]

PROJECTS = [
    (
        "RAG-based Financial Q&A",
        "Built a retrieval-augmented generation system over 10-K filings using LangChain + Claude API. Achieved 91% answer accuracy on held-out financial questions.",
        ["LangChain", "Claude API", "FAISS", "FastAPI"],
    ),
    (
        "LLM Vulnerability Tester",
        "Automated jailbreak and prompt-injection red-teaming against 6 open-source LLMs. Published findings and a reusable test harness on GitHub.",
        ["Python", "OpenAI API", "HuggingFace", "pytest"],
    ),
    (
        "TSX Sentiment Dashboard",
        "Real-time dashboard aggregating news sentiment for 50 TSX-listed stocks using FinBERT, Redis pub/sub, and Streamlit.",
        ["FinBERT", "Redis", "Streamlit", "yfinance"],
    ),
]

# ══════════════════════════════════════════════════════════════════════════════
# SIDEBAR
# ══════════════════════════════════════════════════════════════════════════════
with st.sidebar:
    st.markdown('<div class="nav-label">✦ Navigation</div>', unsafe_allow_html=True)

    # Widget 1 — Section selector
    section = st.selectbox(
        "Section",
        ["About", "Experience", "Education", "Skills", "Projects"],
    )

    st.markdown("<hr style='border-color:#1e1e1e;margin:1.2rem 0'>", unsafe_allow_html=True)

    # Widget 2 — Skills category filter
    skill_cat = st.selectbox(
        "Skills Category",
        ["All", "Technical", "Business", "Language"],
    )

    # Widget 3 — Minimum years of experience filter
    min_exp = st.slider("Min. years of experience", 0, 2, 0, step=1)

    # Widget 4 — Chart style
    chart_style = st.selectbox("Skills Chart Style", ["Horizontal Bar", "Radar"])

    # Widget 5 — Show certifications
    show_certs = st.checkbox("Show Certifications", value=True)

    st.markdown("<hr style='border-color:#1e1e1e;margin:1.2rem 0'>", unsafe_allow_html=True)
    st.markdown(
        '<div style="font-family:\'DM Mono\',monospace;font-size:0.62rem;'
        'letter-spacing:0.15em;text-transform:uppercase;color:#333;">'
        'Fengyuan Tian · 2026</div>',
        unsafe_allow_html=True,
    )

# ══════════════════════════════════════════════════════════════════════════════
# HEADER — always visible
# ══════════════════════════════════════════════════════════════════════════════
st.markdown("""
<div class="name-banner">
  <h1>Fengyuan Tian</h1>
  <div class="tagline">MBA Candidate &nbsp;·&nbsp; Data &amp; AI &nbsp;·&nbsp; Rotman School of Management</div>
  <div class="contact-row">
    <span>📍 Toronto, ON</span>
    <span>✉ <a href="#">fengyuan.tian@rotman.utoronto.ca</a></span>
    <span>🔗 <a href="#">linkedin.com/in/fengyuan-tian</a></span>
    <span>💻 <a href="#">github.com/fengyuan-tian</a></span>
  </div>
</div>
""", unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════════════
# ABOUT
# ══════════════════════════════════════════════════════════════════════════════
if section == "About":
    st.markdown('<div class="section-label">Profile</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-title">About Me</div>', unsafe_allow_html=True)

    st.markdown("""
    <div class="about-text">
    MBA candidate at the Rotman School of Management with a dual background in electrical
    engineering and financial data analytics. I specialise in applying large language models
    and machine-learning methods to real business problems — from credit-risk modelling to
    AI-powered document Q&amp;A systems.<br><br>
    Previously worked at TD Bank Group as a data analyst and at Deloitte as a technology
    consultant. I am passionate about the intersection of AI, finance, and product strategy,
    and actively exploring roles in AI product management and quantitative strategy.
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="stat-row">
      <div class="stat-box"><div class="stat-num">3+</div><div class="stat-lbl">Years Experience</div></div>
      <div class="stat-box"><div class="stat-num">5</div><div class="stat-lbl">Projects Shipped</div></div>
      <div class="stat-box"><div class="stat-num">2</div><div class="stat-lbl">Companies</div></div>
      <div class="stat-box"><div class="stat-num">3.9</div><div class="stat-lbl">MBA GPA</div></div>
    </div>
    """, unsafe_allow_html=True)

    if show_certs:
        st.markdown("<hr class='my-divider'>", unsafe_allow_html=True)
        st.markdown('<div class="section-label">Certifications</div>', unsafe_allow_html=True)
        pills = "".join(f'<div class="cert-pill">{c}</div>' for c in CERTS)
        st.markdown(f'<div class="cert-grid">{pills}</div>', unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════════════
# EXPERIENCE
# ══════════════════════════════════════════════════════════════════════════════
elif section == "Experience":
    st.markdown('<div class="section-label">Career History</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-title">Work Experience</div>', unsafe_allow_html=True)

    filtered = [j for j in EXPERIENCE if j["years"] >= min_exp]
    if not filtered:
        st.info("No roles match the selected minimum years filter. Try lowering the slider.")

    for job in filtered:
        tags_html = "".join(f'<span class="tag">{t}</span>' for t in job["tags"])
        st.markdown(f"""
        <div class="job-card">
          <div class="job-title">{job['title']}</div>
          <div class="job-meta">{job['company']} &nbsp;·&nbsp; {job['period']}</div>
          <div class="job-desc">{job['desc']}</div>
          <div style="margin-top:0.9rem">{tags_html}</div>
        </div>
        """, unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════════════
# EDUCATION
# ══════════════════════════════════════════════════════════════════════════════
elif section == "Education":
    st.markdown('<div class="section-label">Academic Background</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-title">Education</div>', unsafe_allow_html=True)

    for edu in EDUCATION:
        st.markdown(f"""
        <div class="edu-card">
          <span class="edu-year">{edu['year']}</span>
          <div class="edu-degree">{edu['degree']}</div>
          <div class="edu-school">{edu['school']}</div>
          <div style="font-size:0.78rem;color:#666;margin-top:0.4rem;
                      font-family:'DM Mono',monospace">{edu['note']}</div>
        </div>
        """, unsafe_allow_html=True)

    # Education table
    st.markdown("<hr class='my-divider'>", unsafe_allow_html=True)
    st.markdown('<div class="section-label">Summary Table</div>', unsafe_allow_html=True)
    edu_df = pd.DataFrame([
        {
            "Degree": e["degree"],
            "Institution": e["school"].split("—")[0].strip(),
            "Period": e["year"],
            "Notes": e["note"],
        }
        for e in EDUCATION
    ])
    st.dataframe(
        edu_df,
        use_container_width=True,
        hide_index=True,
        column_config={
            "Degree":      st.column_config.TextColumn(width="large"),
            "Institution": st.column_config.TextColumn(width="medium"),
            "Period":      st.column_config.TextColumn(width="small"),
            "Notes":       st.column_config.TextColumn(width="medium"),
        },
    )

# ══════════════════════════════════════════════════════════════════════════════
# SKILLS
# ══════════════════════════════════════════════════════════════════════════════
elif section == "Skills":
    st.markdown('<div class="section-label">Capabilities</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-title">Skills & Proficiency</div>', unsafe_allow_html=True)

    if skill_cat == "All":
        filt = SKILLS
    else:
        filt = {k: v for k, v in SKILLS.items() if v[0] == skill_cat}

    names  = list(filt.keys())
    cats   = [v[0] for v in filt.values()]
    scores = [v[1] for v in filt.values()]

    color_map = {"Technical": "#c9a84c", "Business": "#7a9bb5", "Language": "#8b7b9e"}
    bar_colors = [color_map.get(c, "#888") for c in cats]

    if chart_style == "Horizontal Bar":
        fig = go.Figure(go.Bar(
            x=scores, y=names,
            orientation="h",
            marker=dict(color=bar_colors, line=dict(width=0)),
            text=[f"{s}%" for s in scores],
            textposition="outside",
            textfont=dict(family="DM Mono, monospace", size=11, color="#888"),
            hovertemplate="%{y}: %{x}%<extra></extra>",
        ))
        fig.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font=dict(family="DM Mono, monospace", color="#888"),
            xaxis=dict(range=[0, 115], showgrid=True, gridcolor="#1e1e1e",
                       tickfont=dict(size=10), zeroline=False),
            yaxis=dict(autorange="reversed", tickfont=dict(size=12, color="#ccc")),
            margin=dict(l=10, r=60, t=20, b=20),
            height=max(300, len(names) * 40),
            showlegend=False,
        )
    else:
        closed_names  = names  + [names[0]]
        closed_scores = scores + [scores[0]]
        fig = go.Figure(go.Scatterpolar(
            r=closed_scores,
            theta=closed_names,
            fill="toself",
            line=dict(color="#c9a84c", width=2),
            fillcolor="rgba(201,168,76,0.12)",
            hovertemplate="%{theta}: %{r}%<extra></extra>",
        ))
        fig.update_layout(
            polar=dict(
                bgcolor="rgba(0,0,0,0)",
                radialaxis=dict(visible=True, range=[0, 100],
                                gridcolor="#2a2a2a", tickfont=dict(size=9, color="#555")),
                angularaxis=dict(tickfont=dict(size=10, color="#ccc"), gridcolor="#2a2a2a"),
            ),
            paper_bgcolor="rgba(0,0,0,0)",
            font=dict(family="DM Mono, monospace", color="#888"),
            margin=dict(l=60, r=60, t=40, b=40),
            height=460,
            showlegend=False,
        )

    st.plotly_chart(fig, use_container_width=True)

    # Skills table with progress bars
    st.markdown("<hr class='my-divider'>", unsafe_allow_html=True)
    st.markdown('<div class="section-label">Detail Table</div>', unsafe_allow_html=True)
    skills_df = pd.DataFrame({
        "Skill":        names,
        "Category":     cats,
        "Proficiency":  scores,
    })
    st.dataframe(
        skills_df,
        use_container_width=True,
        hide_index=True,
        column_config={
            "Skill":       st.column_config.TextColumn(width="medium"),
            "Category":    st.column_config.TextColumn(width="small"),
            "Proficiency": st.column_config.ProgressColumn(
                "Proficiency (%)", min_value=0, max_value=100, format="%d%%"
            ),
        },
    )

# ══════════════════════════════════════════════════════════════════════════════
# PROJECTS
# ══════════════════════════════════════════════════════════════════════════════
elif section == "Projects":
    st.markdown('<div class="section-label">Selected Work</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-title">Projects</div>', unsafe_allow_html=True)

    for title, desc, tags in PROJECTS:
        tags_html = "".join(f'<span class="tag">{t}</span>' for t in tags)
        st.markdown(f"""
        <div class="job-card">
          <div class="job-title">{title}</div>
          <div class="job-desc" style="margin-top:0.6rem">{desc}</div>
          <div style="margin-top:0.9rem">{tags_html}</div>
        </div>
        """, unsafe_allow_html=True)

    if show_certs:
        st.markdown("<hr class='my-divider'>", unsafe_allow_html=True)
        st.markdown('<div class="section-label">Certifications</div>', unsafe_allow_html=True)
        pills = "".join(f'<div class="cert-pill">{c}</div>' for c in CERTS)
        st.markdown(f'<div class="cert-grid">{pills}</div>', unsafe_allow_html=True)
