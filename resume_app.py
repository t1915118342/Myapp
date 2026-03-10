import streamlit as st
import pandas as pd
import plotly.graph_objects as go

# ── Page config ───────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Fengyuan (Louis) Tian · Resume",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Custom CSS ────────────────────────────────────────────────────────────────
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

[data-testid="stSidebar"] { background: #111111; border-right: 1px solid #2a2a2a; }
[data-testid="stSidebar"] label {
    font-family: 'DM Mono', monospace !important;
    font-size: 0.72rem !important;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    color: #888 !important;
}

.name-banner { padding: 3rem 0 2rem; border-bottom: 1px solid #2a2a2a; margin-bottom: 2rem; }
.name-banner h1 {
    font-family: 'Playfair Display', serif;
    font-size: 3.6rem; font-weight: 700;
    letter-spacing: -0.02em; color: #f0e8d8; line-height: 1.1; margin: 0;
}
.name-banner .tagline {
    font-family: 'DM Mono', monospace; font-size: 0.8rem;
    letter-spacing: 0.2em; text-transform: uppercase; color: #c9a84c; margin-top: 0.6rem;
}
.name-banner .contact-row {
    margin-top: 1.2rem; font-family: 'DM Mono', monospace;
    font-size: 0.75rem; color: #666; letter-spacing: 0.05em;
}
.name-banner .contact-row span { margin-right: 2rem; }
.name-banner .contact-row a { color: #c9a84c; text-decoration: none; }

.section-label {
    font-family: 'DM Mono', monospace; font-size: 0.65rem;
    letter-spacing: 0.3em; text-transform: uppercase; color: #c9a84c; margin-bottom: 0.4rem;
}
.section-title {
    font-family: 'Playfair Display', serif; font-size: 2rem; font-weight: 600;
    color: #f0e8d8; margin: 0 0 1.5rem; padding-bottom: 0.75rem; border-bottom: 1px solid #2a2a2a;
}

.job-card {
    background: #111; border: 1px solid #1e1e1e;
    border-left: 3px solid #c9a84c; border-radius: 4px;
    padding: 1.4rem 1.6rem; margin-bottom: 1rem;
}
.job-title { font-family: 'Playfair Display', serif; font-size: 1.1rem; color: #f0e8d8; font-weight: 600; }
.job-company { font-size: 0.85rem; color: #c9a84c; margin: 0.2rem 0 0.1rem; font-weight: 600; }
.job-company-desc { font-size: 0.78rem; color: #555; font-style: italic; margin-bottom: 0.6rem; }
.job-meta { font-family: 'DM Mono', monospace; font-size: 0.7rem; color: #666; letter-spacing: 0.08em; margin-bottom: 0.8rem; }
.job-bullets { list-style: none; padding: 0; margin: 0; }
.job-bullets li { font-size: 0.88rem; color: #aaa; line-height: 1.7; padding-left: 1.2rem; position: relative; margin-bottom: 0.3rem; }
.job-bullets li::before { content: "→"; position: absolute; left: 0; color: #c9a84c; }

.edu-card {
    background: #0f0f0f; border: 1px solid #1e1e1e;
    border-radius: 4px; padding: 1.2rem 1.5rem; margin-bottom: 0.8rem;
}
.edu-degree { font-family: 'Playfair Display', serif; font-size: 1.05rem; color: #f0e8d8; }
.edu-school { font-family: 'DM Mono', monospace; font-size: 0.72rem; color: #c9a84c; margin-top: 0.2rem; letter-spacing: 0.06em; }
.edu-year { font-family: 'DM Mono', monospace; font-size: 0.68rem; color: #555; float: right; }
.edu-bullets { list-style: none; padding: 0; margin: 0.6rem 0 0; }
.edu-bullets li { font-size: 0.82rem; color: #888; padding-left: 1.2rem; position: relative; margin-bottom: 0.25rem; }
.edu-bullets li::before { content: "·"; position: absolute; left: 0; color: #c9a84c; }

.about-text { font-size: 1.0rem; color: #bbb; line-height: 1.85; max-width: 800px; }

.stat-row { display: flex; gap: 1rem; margin: 1.5rem 0; flex-wrap: wrap; }
.stat-box { background: #111; border: 1px solid #222; border-radius: 4px; padding: 1.1rem 1.4rem; min-width: 130px; flex: 1; }
.stat-num { font-family: 'Playfair Display', serif; font-size: 2rem; color: #c9a84c; line-height: 1; }
.stat-lbl { font-family: 'DM Mono', monospace; font-size: 0.62rem; letter-spacing: 0.15em; text-transform: uppercase; color: #555; margin-top: 0.3rem; }

.tag {
    display: inline-block; background: #1e1a12; border: 1px solid #3a3020;
    color: #c9a84c; font-family: 'DM Mono', monospace; font-size: 0.63rem;
    letter-spacing: 0.08em; padding: 2px 8px; border-radius: 2px; margin: 0.3rem 0.3rem 0 0;
}

.cert-grid { display: flex; flex-wrap: wrap; gap: 0.6rem; margin-top: 0.5rem; }
.cert-pill {
    background: #111; border: 1px solid #2e2e2e; border-radius: 3px;
    padding: 0.5rem 1rem; font-family: 'DM Mono', monospace;
    font-size: 0.72rem; color: #999; letter-spacing: 0.06em;
}
.my-divider { border: none; border-top: 1px solid #1e1e1e; margin: 2.5rem 0; }
.nav-label { font-family: 'Playfair Display', serif; font-size: 1.15rem; color: #f0e8d8; margin-bottom: 1.2rem; }
</style>
""", unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════════════
# DATA  — from Louis Tian's actual resume
# ══════════════════════════════════════════════════════════════════════════════

EXPERIENCE = [
    {
        "title": "Market Research Analyst Intern",
        "company": "CITIC Securities",
        "company_desc": "One of China's largest full-service investment banks offering investment banking and asset management services",
        "location": "Dalian, China",
        "period": "July 2024 – September 2024",
        "bullets": [
            "Led a six-member team delivering 15+ presentations on macroeconomic trends and equity markets",
            "Retrieved bond data from the Wind Terminal and leveraged R and Time Series for arbitrage analysis",
            "Visualized sales performance of 300+ branches in Tableau to determine post-deal business strategies",
            "Built risk-adjusted portfolio models improving projected returns by 12% vs. benchmark",
        ],
        "tags": ["R", "Time Series", "Tableau", "Portfolio Modelling", "Wind Terminal"],
    },
    {
        "title": "Investment Banking Analyst Intern",
        "company": "Guotai Junan Securities",
        "company_desc": "Leading Chinese securities firm providing investment banking, wealth management, and trading services",
        "location": "Remote, China",
        "period": "September 2023 – November 2023",
        "bullets": [
            "Automated weekly reporting by transforming datasets with SQL and Excel, reducing turnaround time by 40%",
            "Developed DCF and comparable company models informing 3 IPO and M&A projects",
            "Conducted in-depth industry and policy analysis within energy sector, synthesized 10+ companies' data (sales, financial and ESG metrics) into Power BI dashboards",
            "Drafted IPO prospectuses ensuring compliance with government policies with 100% accuracy",
        ],
        "tags": ["SQL", "Excel", "DCF", "Power BI", "IPO/M&A", "ESG Analysis"],
    },
]

EDUCATION = [
    {
        "degree": "Master of Management Analytics Candidate",
        "school": "Rotman School of Management, University of Toronto",
        "year": "2026",
        "bullets": [
            "Entrance Award Recipient",
            "Management Consulting Association, Active Member",
        ],
    },
    {
        "degree": "Honours Bachelor of Science — Mathematics & Statistics",
        "school": "University of Toronto",
        "year": "2025",
        "bullets": [
            "Dean's List | Graduated with High Distinction",
            "Chinese Undergraduate Association — Event Dept: organized 8+ campus events with 500+ attendees",
            "Managed a cross-functional team of 12 volunteers, delivering events on time and within budget",
        ],
    },
]

SKILLS = {
    "Python":              ("Programming", 88),
    "R":                   ("Programming", 85),
    "SQL":                 ("Programming", 82),
    "SAS":                 ("Programming", 65),
    "Excel / PowerPoint":  ("Software",    92),
    "Tableau":             ("Software",    85),
    "Power BI":            ("Software",    80),
    "Bloomberg":           ("Software",    75),
    "DCF / Valuation":     ("Finance",     88),
    "Comparable Analysis": ("Finance",     85),
    "Market Research":     ("Finance",     90),
    "Risk Analysis":       ("Finance",     82),
}

TECH_SKILLS_TABLE = {
    "Category": ["Programming Languages", "Software & Applications", "Consulting & Analytics"],
    "Skills": [
        "Python, R, SQL, SAS",
        "Excel, PowerPoint, Tableau, Bloomberg, Power BI, Visual Studio",
        "DCF, Comparable Analysis, Market Research, Strategic Planning, Valuation, Risk Analysis",
    ],
}

PROJECTS = [
    {
        "title": "Advancing House Price Forecasting with Deep Learning",
        "year": "2024",
        "venue": "Published in EMITI 2024 · Research Advisor: Mark Vogelsberger, MIT",
        "bullets": [
            "Built predictive models (CNNs, GANs) improving forecast accuracy by 22% on 50,000+ data points",
            "Developed and optimized TensorFlow and Keras models with Adam optimizer, MSE loss function, 12+ features",
        ],
        "tags": ["Python", "TensorFlow", "Keras", "CNNs", "GANs", "Deep Learning"],
    },
    {
        "title": "Stock Value Analysis Based on the DDM Model",
        "year": "2023",
        "venue": "Published in EMFRM 2023 · Research Advisor: Arhat Virdi, Oxford University",
        "bullets": [
            "Applied DDM, CAPM and P/E analysis on 10 years of historical data to evaluate corporate value",
        ],
        "tags": ["R", "DDM", "CAPM", "P/E Analysis", "Financial Modelling"],
    },
]

ACHIEVEMENTS = [
    "iGEM — The Heart of Synthetic Biology · Global Silver Medal (led sponsorship, outreach; presented in Boston finals)",
    "Volunteering — Marathon guide for visually impaired runners; rural online teacher for 30+ students; tutor for low-income students",
    "Badminton — 2× Shanghai League Silver Medalist, Team Captain; initiated school's first tournament (now annual)",
]

# ══════════════════════════════════════════════════════════════════════════════
# SIDEBAR
# ══════════════════════════════════════════════════════════════════════════════
with st.sidebar:
    st.markdown('<div class="nav-label">✦ Navigation</div>', unsafe_allow_html=True)

    # Widget 1 — Section selector
    section = st.selectbox(
        "Section",
        ["About", "Experience", "Education", "Skills", "Projects & Achievements"],
    )

    st.markdown("<hr style='border-color:#1e1e1e;margin:1.2rem 0'>", unsafe_allow_html=True)

    # Widget 2 — Skills category filter
    skill_cat = st.selectbox(
        "Skills Category",
        ["All", "Programming", "Software", "Finance"],
    )

    # Widget 3 — Chart style
    chart_style = st.selectbox("Skills Chart Style", ["Horizontal Bar", "Radar"])

    # Widget 4 — Show achievements toggle
    show_achievements = st.checkbox("Show Achievements & Interests", value=True)

    # Widget 5 — Highlight metric
    highlight = st.selectbox(
        "Highlight Metric",
        ["Returns improved +12%", "Turnaround time −40%", "Forecast accuracy +22%", "Events: 500+ attendees"],
    )

    st.markdown("<hr style='border-color:#1e1e1e;margin:1.2rem 0'>", unsafe_allow_html=True)
    st.markdown(
        '<div style="font-family:\'DM Mono\',monospace;font-size:0.62rem;'
        'letter-spacing:0.15em;text-transform:uppercase;color:#333;">'
        'Fengyuan (Louis) Tian · 2026</div>',
        unsafe_allow_html=True,
    )

# ══════════════════════════════════════════════════════════════════════════════
# HEADER
# ══════════════════════════════════════════════════════════════════════════════
st.markdown("""
<div class="name-banner">
  <h1>Fengyuan (Louis) Tian</h1>
  <div class="tagline">Strategy Analyst &nbsp;·&nbsp; MMA Candidate &nbsp;·&nbsp; Rotman School of Management</div>
  <div class="contact-row">
    <span>📞 (437) 361-6819</span>
    <span>✉ <a href="mailto:fy.tian@rotman.utoronto.ca">fy.tian@rotman.utoronto.ca</a></span>
    <span>🔗 <a href="https://linkedin.com/in/louistian" target="_blank">linkedin.com/in/louistian</a></span>
  </div>
</div>
""", unsafe_allow_html=True)

# ── Highlight banner (Widget 5 effect) ────────────────────────────────────────
highlight_map = {
    "Returns improved +12%":      ("📈", "Portfolio returns improved", "+12% vs. benchmark", "CITIC Securities"),
    "Turnaround time −40%":       ("⚡", "Reporting turnaround time reduced", "−40%", "Guotai Junan Securities"),
    "Forecast accuracy +22%":     ("🤖", "Deep learning forecast accuracy improved", "+22%", "EMITI 2024 Research"),
    "Events: 500+ attendees":     ("🎯", "Campus events organized with", "500+ attendees", "UofT CUA"),
}
icon, label, metric, source = highlight_map[highlight]
st.markdown(f"""
<div style="background:#1a1500;border:1px solid #3a3020;border-radius:4px;
            padding:0.9rem 1.4rem;margin-bottom:1.8rem;display:flex;align-items:center;gap:1rem">
  <span style="font-size:1.6rem">{icon}</span>
  <div>
    <span style="font-family:'DM Mono',monospace;font-size:0.7rem;color:#888;
                 letter-spacing:0.1em;text-transform:uppercase">{source}</span><br>
    <span style="font-size:0.92rem;color:#ccc">{label} </span>
    <span style="font-family:'Playfair Display',serif;font-size:1.3rem;
                 color:#c9a84c;font-weight:700">{metric}</span>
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
    Strategy Analyst with strong foundations in mathematics, statistics, and financial modeling.
    Experienced in investment banking and market research at two of China's leading securities firms —
    CITIC Securities and Guotai Junan Securities.<br><br>
    Skilled in applying Python, R, and SQL to support valuation, transaction strategy, and business
    transformation. Conducted energy sector analysis, synthesizing data from 10+ companies into
    interactive dashboards that guided executive decisions.<br><br>
    Currently pursuing a Master of Management Analytics at Rotman School of Management, University
    of Toronto, with a focus on data-driven strategy and financial analytics.
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="stat-row">
      <div class="stat-box"><div class="stat-num">2</div><div class="stat-lbl">Internships</div></div>
      <div class="stat-box"><div class="stat-num">2</div><div class="stat-lbl">Publications</div></div>
      <div class="stat-box"><div class="stat-num">15+</div><div class="stat-lbl">Presentations</div></div>
      <div class="stat-box"><div class="stat-num">500+</div><div class="stat-lbl">Event Attendees</div></div>
    </div>
    """, unsafe_allow_html=True)

    if show_achievements:
        st.markdown("<hr class='my-divider'>", unsafe_allow_html=True)
        st.markdown('<div class="section-label">Achievements & Interests</div>', unsafe_allow_html=True)
        for a in ACHIEVEMENTS:
            st.markdown(f"""
            <div style="background:#111;border:1px solid #1e1e1e;border-radius:4px;
                        padding:0.9rem 1.2rem;margin-bottom:0.6rem;
                        font-size:0.88rem;color:#aaa;line-height:1.6">
              {a}
            </div>
            """, unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════════════
# EXPERIENCE
# ══════════════════════════════════════════════════════════════════════════════
elif section == "Experience":
    st.markdown('<div class="section-label">Professional History</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-title">Work Experience</div>', unsafe_allow_html=True)

    for job in EXPERIENCE:
        tags_html = "".join(f'<span class="tag">{t}</span>' for t in job["tags"])
        bullets_html = "".join(f"<li>{b}</li>" for b in job["bullets"])
        st.markdown(f"""
        <div class="job-card">
          <div class="job-title">{job['title']}</div>
          <div class="job-company">{job['company']} &nbsp;·&nbsp; {job['location']}</div>
          <div class="job-company-desc">{job['company_desc']}</div>
          <div class="job-meta">{job['period']}</div>
          <ul class="job-bullets">{bullets_html}</ul>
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
        bullets_html = "".join(f"<li>{b}</li>" for b in edu["bullets"])
        st.markdown(f"""
        <div class="edu-card">
          <span class="edu-year">{edu['year']}</span>
          <div class="edu-degree">{edu['degree']}</div>
          <div class="edu-school">{edu['school']}</div>
          <ul class="edu-bullets">{bullets_html}</ul>
        </div>
        """, unsafe_allow_html=True)

    # Summary table
    st.markdown("<hr class='my-divider'>", unsafe_allow_html=True)
    st.markdown('<div class="section-label">Summary Table</div>', unsafe_allow_html=True)
    edu_df = pd.DataFrame([
        {
            "Degree": e["degree"],
            "Institution": e["school"].split(",")[0],
            "Year": e["year"],
            "Highlights": e["bullets"][0],
        }
        for e in EDUCATION
    ])
    st.dataframe(edu_df, use_container_width=True, hide_index=True,
        column_config={
            "Degree":       st.column_config.TextColumn(width="large"),
            "Institution":  st.column_config.TextColumn(width="medium"),
            "Year":         st.column_config.TextColumn(width="small"),
            "Highlights":   st.column_config.TextColumn(width="medium"),
        })

# ══════════════════════════════════════════════════════════════════════════════
# SKILLS
# ══════════════════════════════════════════════════════════════════════════════
elif section == "Skills":
    st.markdown('<div class="section-label">Capabilities</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-title">Technical Skills</div>', unsafe_allow_html=True)

    # Category filter (Widget 2)
    if skill_cat == "All":
        filt = SKILLS
    else:
        filt = {k: v for k, v in SKILLS.items() if v[0] == skill_cat}

    names  = list(filt.keys())
    cats   = [v[0] for v in filt.values()]
    scores = [v[1] for v in filt.values()]

    color_map = {"Programming": "#c9a84c", "Software": "#7a9bb5", "Finance": "#8b7b9e"}
    bar_colors = [color_map.get(c, "#888") for c in cats]

    # Chart (Widget 3)
    if chart_style == "Horizontal Bar":
        fig = go.Figure(go.Bar(
            x=scores, y=names, orientation="h",
            marker=dict(color=bar_colors, line=dict(width=0)),
            text=[f"{s}%" for s in scores],
            textposition="outside",
            textfont=dict(family="DM Mono, monospace", size=11, color="#888"),
            hovertemplate="%{y}: %{x}%<extra></extra>",
        ))
        fig.update_layout(
            paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
            font=dict(family="DM Mono, monospace", color="#888"),
            xaxis=dict(range=[0, 115], showgrid=True, gridcolor="#1e1e1e",
                       tickfont=dict(size=10), zeroline=False),
            yaxis=dict(autorange="reversed", tickfont=dict(size=12, color="#ccc")),
            margin=dict(l=10, r=60, t=20, b=20),
            height=max(300, len(names) * 42),
            showlegend=False,
        )
    else:
        fig = go.Figure(go.Scatterpolar(
            r=scores + [scores[0]], theta=names + [names[0]],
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
            height=460, showlegend=False,
        )

    st.plotly_chart(fig, use_container_width=True)

    # Skills table with progress bars
    st.markdown("<hr class='my-divider'>", unsafe_allow_html=True)
    st.markdown('<div class="section-label">Full Skills Table</div>', unsafe_allow_html=True)
    skills_df = pd.DataFrame({"Skill": names, "Category": cats, "Proficiency": scores})
    st.dataframe(skills_df, use_container_width=True, hide_index=True,
        column_config={
            "Skill":       st.column_config.TextColumn(width="medium"),
            "Category":    st.column_config.TextColumn(width="small"),
            "Proficiency": st.column_config.ProgressColumn(
                "Proficiency (%)", min_value=0, max_value=100, format="%d%%"),
        })

    # Tech skills summary table (from resume)
    st.markdown("<hr class='my-divider'>", unsafe_allow_html=True)
    st.markdown('<div class="section-label">Skills by Category</div>', unsafe_allow_html=True)
    st.dataframe(
        pd.DataFrame(TECH_SKILLS_TABLE),
        use_container_width=True, hide_index=True,
        column_config={
            "Category": st.column_config.TextColumn(width="small"),
            "Skills":   st.column_config.TextColumn(width="large"),
        },
    )

# ══════════════════════════════════════════════════════════════════════════════
# PROJECTS & ACHIEVEMENTS
# ══════════════════════════════════════════════════════════════════════════════
elif section == "Projects & Achievements":
    st.markdown('<div class="section-label">Research & Technical Work</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-title">Projects</div>', unsafe_allow_html=True)

    for proj in PROJECTS:
        tags_html = "".join(f'<span class="tag">{t}</span>' for t in proj["tags"])
        bullets_html = "".join(f"<li>{b}</li>" for b in proj["bullets"])
        st.markdown(f"""
        <div class="job-card">
          <div class="job-title">{proj['title']} <span style="font-family:'DM Mono',monospace;
               font-size:0.65rem;color:#555;font-weight:400;margin-left:0.5rem">({proj['year']})</span></div>
          <div style="font-family:'DM Mono',monospace;font-size:0.7rem;color:#c9a84c;
                      margin:0.3rem 0 0.7rem;letter-spacing:0.05em">{proj['venue']}</div>
          <ul class="job-bullets">{bullets_html}</ul>
          <div style="margin-top:0.9rem">{tags_html}</div>
        </div>
        """, unsafe_allow_html=True)

    if show_achievements:
        st.markdown("<hr class='my-divider'>", unsafe_allow_html=True)
        st.markdown('<div class="section-label">Additional Achievements & Interests</div>', unsafe_allow_html=True)
        for a in ACHIEVEMENTS:
            st.markdown(f"""
            <div style="background:#111;border:1px solid #1e1e1e;border-radius:4px;
                        padding:0.9rem 1.2rem;margin-bottom:0.6rem;
                        font-size:0.88rem;color:#aaa;line-height:1.6">{a}</div>
            """, unsafe_allow_html=True)
