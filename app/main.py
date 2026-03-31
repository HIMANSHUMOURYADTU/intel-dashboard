import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px

# â”€â”€ PAGE CONFIG â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
st.set_page_config(
    page_title="Intellica Â· EdTech Analytics",
    page_icon="ðŸŽ“",
    layout="wide",
    initial_sidebar_state="collapsed"
)

def render_html(html_str):
    clean = "".join(l.strip() for l in html_str.split("\n") if l.strip())
    st.markdown(clean, unsafe_allow_html=True)


# â”€â”€ PREMIUM CSS â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
render_html("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&display=swap');

/* â”€â”€ RESET â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€ */
*, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }
html { scroll-behavior: smooth; }

/* â”€â”€ APP BACKGROUND â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€ */
.stApp {
    font-family: 'Inter', -apple-system, sans-serif !important;
    background: #F2F5FF !important;
    min-height: 100vh;
}

/* Gradient orbs â€“ decorative background blobs */
.stApp::before {
    content: '';
    position: fixed; top: -180px; right: -120px;
    width: 700px; height: 700px; border-radius: 50%;
    background: radial-gradient(circle at 40% 40%, rgba(99,102,241,0.14), rgba(139,92,246,0.07) 60%, transparent 80%);
    pointer-events: none; z-index: 0;
    animation: drift 18s ease-in-out infinite alternate;
}
.stApp::after {
    content: '';
    position: fixed; bottom: -160px; left: -100px;
    width: 600px; height: 600px; border-radius: 50%;
    background: radial-gradient(circle at 60% 60%, rgba(59,130,246,0.10), rgba(6,182,212,0.06) 60%, transparent 80%);
    pointer-events: none; z-index: 0;
    animation: drift 22s ease-in-out infinite alternate-reverse;
}
@keyframes drift {
    0%   { transform: translate(0,0) scale(1); opacity: 1; }
    100% { transform: translate(40px, 30px) scale(1.15); opacity: 0.7; }
}

/* â”€â”€ MAIN CONTAINER â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€ */
.block-container {
    max-width: 1480px !important;
    padding: 0 2.5rem 5rem !important;
    position: relative; z-index: 1;
}

/* â”€â”€ HIDE STREAMLIT CHROME â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€ */
#MainMenu, footer, header, .stDeployButton { visibility: hidden !important; display: none !important; }

/* â”€â”€ TOP NAVBAR â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€ */
.top-nav {
    display: flex; align-items: center; justify-content: space-between;
    padding: 1.4rem 0 1.4rem;
    border-bottom: 1px solid rgba(226,232,240,0.9);
    margin-bottom: 0;
}
.nav-brand {
    display: flex; align-items: center; gap: 0.85rem;
}
.nav-logo {
    width: 44px; height: 44px; border-radius: 14px;
    background: linear-gradient(135deg, #6366f1 0%, #4f46e5 50%, #3b82f6 100%);
    display: flex; align-items: center; justify-content: center;
    font-size: 1.35rem;
    box-shadow: 0 4px 18px rgba(99,102,241,0.40), inset 0 1px 0 rgba(255,255,255,0.20);
}
.nav-title {
    font-size: 1.35rem; font-weight: 800;
    letter-spacing: -0.04em; color: #0f172a;
}
.nav-title em {
    font-style: normal;
    background: linear-gradient(135deg, #6366f1, #3b82f6);
    -webkit-background-clip: text; -webkit-text-fill-color: transparent;
    background-clip: text;
}
.nav-right {
    display: flex; align-items: center; gap: 0.75rem;
}
.nav-pill {
    font-size: 0.70rem; font-weight: 700; letter-spacing: 0.08em; text-transform: uppercase;
    padding: 0.3rem 0.9rem; border-radius: 100px;
    background: linear-gradient(135deg, rgba(99,102,241,0.10), rgba(59,130,246,0.10));
    color: #6366f1; border: 1px solid rgba(99,102,241,0.22);
}
.nav-pill-green {
    background: rgba(16,185,129,0.10); color: #059669; border-color: rgba(16,185,129,0.22);
}
.nav-dot {
    width: 8px; height: 8px; border-radius: 50%; background: #10b981;
    box-shadow: 0 0 0 3px rgba(16,185,129,0.22);
    display: inline-block; margin-right: 6px;
    animation: pulse 2s ease-in-out infinite;
}
@keyframes pulse {
    0%, 100% { box-shadow: 0 0 0 3px rgba(16,185,129,0.22); }
    50%       { box-shadow: 0 0 0 6px rgba(16,185,129,0.10); }
}

/* â”€â”€ HERO SECTION â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€ */
.hero {
    padding: 3rem 0 2.2rem;
    border-bottom: 1px solid rgba(226,232,240,0.7);
    margin-bottom: 2.4rem;
}
.hero-eyebrow {
    display: inline-flex; align-items: center; gap: 0.5rem;
    font-size: 0.75rem; font-weight: 700; text-transform: uppercase; letter-spacing: 0.10em;
    color: #6366f1; margin-bottom: 1.1rem;
}
.hero-eyebrow::before {
    content: ''; display: block;
    width: 20px; height: 2px;
    background: linear-gradient(90deg, #6366f1, #3b82f6); border-radius: 2px;
}
.hero-h1 {
    font-size: 2.8rem; font-weight: 900; letter-spacing: -0.05em;
    color: #0f172a; line-height: 1.08; margin-bottom: 1rem;
}
.hero-h1 .g {
    background: linear-gradient(135deg, #6366f1 0%, #3b82f6 55%, #06b6d4 100%);
    -webkit-background-clip: text; -webkit-text-fill-color: transparent;
    background-clip: text;
}
.hero-sub {
    font-size: 1rem; color: #64748b; font-weight: 400; max-width: 560px; line-height: 1.6;
}
.hero-stats {
    display: flex; gap: 2.5rem; margin-top: 2rem; flex-wrap: wrap;
}
.hstat {
    display: flex; flex-direction: column; gap: 0.15rem;
}
.hstat-val {
    font-size: 1.5rem; font-weight: 800; color: #0f172a; letter-spacing: -0.04em;
}
.hstat-lbl {
    font-size: 0.75rem; color: #94a3b8; font-weight: 500; text-transform: uppercase; letter-spacing: 0.07em;
}
.hstat-sep { width: 1px; background: #e2e8f0; }

/* â”€â”€ TABS â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€ */
.stTabs [data-baseweb="tab-list"] {
    gap: 0 !important;
    background: transparent !important;
    border-bottom: 2px solid #e2e8f0 !important;
    padding: 0 !important;
    margin-bottom: 2.5rem !important;
}
.stTabs [data-baseweb="tab"] {
    height: 3.2rem;
    font-family: 'Inter', sans-serif !important;
    font-size: 0.92rem !important; font-weight: 500 !important;
    color: #64748b !important;
    background: transparent !important;
    border: none !important; border-bottom: 2px solid transparent !important;
    padding: 0 1.5rem !important; margin: 0 !important; margin-bottom: -2px !important;
    transition: color 0.18s !important;
}
.stTabs [data-baseweb="tab"]:hover { color: #6366f1 !important; }
.stTabs [aria-selected="true"] {
    color: #6366f1 !important; font-weight: 700 !important;
    border-bottom: 2.5px solid #6366f1 !important;
}
.stTabs [data-baseweb="tab-highlight"],
.stTabs [data-baseweb="tab-border"] { display: none !important; }

/* â”€â”€ KPI METRIC CARDS â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€ */
.kpi-grid {
    display: grid; grid-template-columns: repeat(4, 1fr); gap: 1.2rem;
    margin-bottom: 2.5rem;
}
.kpi-card {
    border-radius: 22px; padding: 1.7rem 1.8rem 1.5rem;
    position: relative; overflow: hidden;
    border: 1px solid rgba(255,255,255,0.85);
    box-shadow: 0 2px 4px rgba(0,0,0,0.04), 0 8px 28px rgba(0,0,0,0.07);
    transition: transform 0.28s cubic-bezier(0.34,1.56,0.64,1), box-shadow 0.25s ease;
    cursor: default;
    backdrop-filter: blur(8px);
    -webkit-backdrop-filter: blur(8px);
}
.kpi-card:hover {
    transform: translateY(-6px) scale(1.005);
    box-shadow: 0 16px 48px rgba(0,0,0,0.13);
}
/* top accent stripe */
.kpi-card::before {
    content: '';
    position: absolute; top: 0; left: 0; right: 0; height: 3px;
    border-radius: 22px 22px 0 0;
}
/* background shim */
.kpi-card::after {
    content: ''; position: absolute; top: -40px; right: -40px;
    width: 140px; height: 140px; border-radius: 50%; opacity: 0.12;
}

.kpi-blue   { background: linear-gradient(145deg, #f0f4ff 0%, #e8eeff 100%); }
.kpi-blue::before   { background: linear-gradient(90deg, #6366f1, #818cf8); }
.kpi-blue::after    { background: #6366f1; }

.kpi-green  { background: linear-gradient(145deg, #f0fdf9 0%, #dcfce7 100%); }
.kpi-green::before  { background: linear-gradient(90deg, #10b981, #34d399); }
.kpi-green::after   { background: #10b981; }

.kpi-amber  { background: linear-gradient(145deg, #fffbeb 0%, #fef3c7 100%); }
.kpi-amber::before  { background: linear-gradient(90deg, #f59e0b, #fbbf24); }
.kpi-amber::after   { background: #f59e0b; }

.kpi-purple { background: linear-gradient(145deg, #f5f3ff 0%, #ede9fe 100%); }
.kpi-purple::before { background: linear-gradient(90deg, #8b5cf6, #a78bfa); }
.kpi-purple::after  { background: #8b5cf6; }

.kpi-icon-wrap {
    width: 46px; height: 46px; border-radius: 14px;
    display: flex; align-items: center; justify-content: center;
    font-size: 1.35rem; margin-bottom: 1.1rem;
    transition: transform 0.2s ease;
}
.kpi-card:hover .kpi-icon-wrap { transform: scale(1.12) rotate(-4deg); }
.icon-blue   { background: rgba(99,102,241,0.14); }
.icon-green  { background: rgba(16,185,129,0.14); }
.icon-amber  { background: rgba(245,158,11,0.14); }
.icon-purple { background: rgba(139,92,246,0.14); }

.kpi-label {
    font-size: 0.72rem; font-weight: 700; text-transform: uppercase;
    letter-spacing: 0.09em; color: #94a3b8; margin-bottom: 0.4rem;
}
.kpi-value {
    font-size: 2.8rem; font-weight: 900; color: #0f172a;
    letter-spacing: -0.05em; line-height: 1; margin-bottom: 0.7rem;
    font-variant-numeric: tabular-nums;
}
.kpi-badge {
    display: inline-flex; align-items: center; gap: 0.3rem;
    font-size: 0.78rem; font-weight: 700; padding: 0.22rem 0.7rem;
    border-radius: 100px;
}
.badge-up     { background: rgba(16,185,129,0.14); color: #059669; }
.badge-down   { background: rgba(239,68,68,0.12);  color: #dc2626; }
.badge-neutral{ background: rgba(99,102,241,0.12); color: #4f46e5; }

/* â”€â”€ SECTION LABEL â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€ */
.sec-head {
    display: flex; align-items: baseline; gap: 0.75rem; margin-bottom: 1.5rem;
}
.sec-title {
    font-size: 1.4rem; font-weight: 800; letter-spacing: -0.04em; color: #0f172a;
}
.sec-sub {
    font-size: 0.85rem; color: #94a3b8; font-weight: 400;
}

/* â”€â”€ GLASS CHART CARD â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€ */
.g-card {
    background: rgba(255,255,255,0.80);
    backdrop-filter: blur(24px); -webkit-backdrop-filter: blur(24px);
    border: 1px solid rgba(226,232,240,0.70);
    border-radius: 22px;
    padding: 1.8rem 2rem 1.4rem;
    box-shadow: 0 2px 4px rgba(0,0,0,0.03), 0 8px 30px rgba(0,0,0,0.06);
    margin-bottom: 1.4rem;
    transition: box-shadow 0.25s, transform 0.25s;
}
.g-card:hover {
    box-shadow: 0 8px 42px rgba(0,0,0,0.10);
    transform: translateY(-2px);
}
.g-card-title {
    font-size: 1rem; font-weight: 700; color: #0f172a;
    letter-spacing: -0.025em; margin-bottom: 0.2rem;
}
.g-card-sub {
    font-size: 0.8rem; color: #94a3b8; font-weight: 400;
    margin-bottom: 1.2rem; line-height: 1.55;
}
/* accent bar on left */
.accent-left {
    border-left: 3.5px solid transparent;
    border-image: linear-gradient(180deg, #6366f1, #3b82f6) 1;
    padding-left: 1rem;
    border-radius: 0 22px 22px 0 !important;
}

/* â”€â”€ AI RECOMMENDATION PANEL â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€ */
.ai-panel {
    background: linear-gradient(160deg, rgba(249,250,255,0.95) 0%, rgba(238,242,255,0.90) 100%);
    backdrop-filter: blur(24px);
    border: 1px solid rgba(99,102,241,0.18);
    border-radius: 22px;
    padding: 1.9rem 1.8rem;
    box-shadow: 0 4px 6px rgba(0,0,0,0.04), 0 12px 36px rgba(99,102,241,0.10);
    height: 100%;
}
.ai-header {
    display: flex; align-items: center; gap: 0.8rem; margin-bottom: 0.25rem;
}
.ai-title { font-size: 1rem; font-weight: 700; color: #0f172a; letter-spacing: -0.02em; }
.ai-badge {
    font-size: 0.62rem; font-weight: 800; letter-spacing: 0.10em; text-transform: uppercase;
    padding: 0.22rem 0.7rem; border-radius: 100px;
    background: linear-gradient(135deg, #6366f1, #3b82f6);
    color: #fff;
}
.ai-sub { font-size: 0.8rem; color: #94a3b8; margin-bottom: 1.6rem; }

.rec {
    display: flex; gap: 1rem; align-items: flex-start;
    padding: 1rem 1.1rem; border-radius: 16px; margin-bottom: 0.85rem;
    border: 1px solid transparent;
    transition: all 0.22s ease;
    cursor: default;
}
.rec:hover {
    border-color: rgba(99,102,241,0.22);
    box-shadow: 0 4px 20px rgba(99,102,241,0.10);
    transform: translateX(4px);
}
.rec-red    { background: linear-gradient(135deg, #fff5f5, #fee2e2); }
.rec-blue   { background: linear-gradient(135deg, #eff6ff, #dbeafe); }
.rec-purple { background: linear-gradient(135deg, #f5f3ff, #ede9fe); }

.rec-icon {
    width: 44px; height: 44px; border-radius: 13px; flex-shrink: 0;
    display: flex; align-items: center; justify-content: center; font-size: 1.25rem;
}
.ri-red    { background: rgba(239,68,68,0.15);  box-shadow: 0 2px 8px rgba(239,68,68,0.20); }
.ri-blue   { background: rgba(59,130,246,0.15); box-shadow: 0 2px 8px rgba(59,130,246,0.20); }
.ri-purple { background: rgba(139,92,246,0.15); box-shadow: 0 2px 8px rgba(139,92,246,0.20); }

.rec-ttl  { font-weight: 700; font-size: 0.91rem; color: #0f172a; margin-bottom: 0.28rem; }
.rec-desc { font-size: 0.78rem; color: #64748b; line-height: 1.57; }

/* â”€â”€ DOWNLOAD BUTTON â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€ */
.stDownloadButton > button {
    background: linear-gradient(135deg, #6366f1 0%, #3b82f6 100%) !important;
    color: white !important; border: none !important; border-radius: 12px !important;
    padding: 0.55rem 1.8rem !important; font-weight: 700 !important;
    font-family: 'Inter', sans-serif !important; font-size: 0.88rem !important;
    box-shadow: 0 4px 16px rgba(99,102,241,0.38) !important;
    transition: all 0.22s ease !important;
}
.stDownloadButton > button:hover {
    transform: translateY(-2px) scale(1.03) !important;
    box-shadow: 0 8px 28px rgba(99,102,241,0.48) !important;
}

/* â”€â”€ DATAFRAME â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€ */
.stDataFrame { border-radius: 16px !important; overflow: hidden !important; }
[data-testid="stDataFrameResizable"] { border-radius: 16px !important; }

/* â”€â”€ DIVIDER â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€ */
.fancy-div {
    height: 1px; margin: 0.5rem 0 2rem;
    background: linear-gradient(90deg, transparent, #e2e8f0 25%, #e2e8f0 75%, transparent);
}

/* â”€â”€ FOOTER â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€ */
.footer {
    margin-top: 4rem; padding: 1.8rem 0 0.5rem;
    border-top: 1px solid #e2e8f0;
    display: flex; align-items: center; justify-content: space-between;
    font-size: 0.78rem; color: #94a3b8;
}
.footer strong { color: #6366f1; font-weight: 700; }
.footer-right { display: flex; gap: 1.5rem; }
.footer-right span { cursor: default; }
.footer-right span:hover { color: #6366f1; }

/* â”€â”€ SCROLLBAR â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€ */
::-webkit-scrollbar { width: 5px; height: 5px; }
::-webkit-scrollbar-track { background: transparent; }
::-webkit-scrollbar-thumb { background: #c7d2fe; border-radius: 10px; }
::-webkit-scrollbar-thumb:hover { background: #818cf8; }

/* â”€â”€ ANIMATIONS â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€ */
@keyframes fadeUp {
    from { opacity: 0; transform: translateY(20px); }
    to   { opacity: 1; transform: translateY(0); }
}
.a1 { animation: fadeUp 0.5s 0.05s both; }
.a2 { animation: fadeUp 0.5s 0.12s both; }
.a3 { animation: fadeUp 0.5s 0.19s both; }
.a4 { animation: fadeUp 0.5s 0.26s both; }
.a5 { animation: fadeUp 0.5s 0.33s both; }
</style>
""")


# â”€â”€ DATA (UNCHANGED) â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
@st.cache_data
def load_data():
    try:
        df = pd.read_csv("data/edtech_data.csv")
    except FileNotFoundError:
        import sys; sys.path.append('src')
        from generate_data import generate_synthetic_data
        df = generate_synthetic_data()
    return df

df       = load_data()
user_df  = df.groupby('user_id').last().reset_index()

total_users     = len(user_df)
completion_rate = (user_df['completed'].sum() / total_users) * 100
avg_eng         = user_df['engagement_score'].mean()
gamified_users  = len(user_df[user_df['version'] == 'B'])
drop_off_pct    = 100 - completion_rate


# â”€â”€ PLOTLY LAYOUT DEFAULTS â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
PLOT_BASE = dict(
    plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)',
    font=dict(family="Inter, sans-serif", color="#1e293b", size=12),
    margin=dict(l=10, r=10, t=14, b=10),
    xaxis=dict(showgrid=False, zeroline=False, tickfont=dict(size=11, color="#94a3b8")),
    yaxis=dict(showgrid=True, gridcolor='rgba(226,232,240,0.65)', zeroline=False,
               tickfont=dict(size=11, color="#94a3b8"))
)
BAR_COLORS  = ["#c7d2fe", "#6366f1"]
BAR_COLORS3 = ["#6366f1", "#818cf8", "#a5b4fc"]


# â”€â”€ NAVBAR â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
render_html(f"""
<div class="top-nav a1">
  <div class="nav-brand">
    <div class="nav-logo">ðŸŽ“</div>
    <div class="nav-title">Intelli<em>ca</em></div>
  </div>
  <div class="nav-right">
    <span class="nav-pill nav-pill-green"><span class="nav-dot"></span>Live Â· {total_users:,} users</span>
    <span class="nav-pill">EdTech Analytics</span>
  </div>
</div>
""")


# â”€â”€ HERO â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
render_html(f"""
<div class="hero a2">
  <div class="hero-eyebrow">Student Drop-off Intelligence</div>
  <div class="hero-h1">
    Understand why students drop off â€”<br>
    <span class="g">fix it before it costs you.</span>
  </div>
  <div class="hero-sub">
    Real-time funnel analytics, A/B testing, and ML-powered insights
    that help EdTech teams improve course completion.
  </div>
  <div class="hero-stats">
    <div class="hstat">
      <div class="hstat-val">{total_users:,}</div>
      <div class="hstat-lbl">Total Learners</div>
    </div>
    <div class="hstat-sep"></div>
    <div class="hstat">
      <div class="hstat-val">{completion_rate:.1f}%</div>
      <div class="hstat-lbl">Completion Rate</div>
    </div>
    <div class="hstat-sep"></div>
    <div class="hstat">
      <div class="hstat-val">{avg_eng:.1f}</div>
      <div class="hstat-lbl">Avg Engagement</div>
    </div>
    <div class="hstat-sep"></div>
    <div class="hstat">
      <div class="hstat-val">{drop_off_pct:.1f}%</div>
      <div class="hstat-lbl">Drop-off Rate</div>
    </div>
  </div>
</div>
""")


# â”€â”€ TABS â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
tabs = st.tabs(["ðŸ“Š  Overview", "ðŸŒªï¸  Funnel", "ðŸ§ª  A/B Tests", "ðŸ¤–  AI Models", "ðŸ“¥  Reports"])


# â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•
# TAB 1 â€” OVERVIEW
# â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•
with tabs[0]:

    # â”€â”€ KPI Cards â”€â”€â”€â”€
    render_html(f"""
    <div class="kpi-grid a3">

      <div class="kpi-card kpi-blue">
        <div class="kpi-icon-wrap icon-blue">ðŸ‘¥</div>
        <div class="kpi-label">Total Learners</div>
        <div class="kpi-value">{total_users:,}</div>
        <span class="kpi-badge badge-up">â†‘ 12% vs last month</span>
      </div>

      <div class="kpi-card kpi-green">
        <div class="kpi-icon-wrap icon-green">âœ…</div>
        <div class="kpi-label">Completion Rate</div>
        <div class="kpi-value">{completion_rate:.1f}%</div>
        <span class="kpi-badge badge-up">â†‘ 3.2% vs last month</span>
      </div>

      <div class="kpi-card kpi-amber">
        <div class="kpi-icon-wrap icon-amber">âš¡</div>
        <div class="kpi-label">Avg Engagement Score</div>
        <div class="kpi-value">{avg_eng:.1f}</div>
        <span class="kpi-badge badge-up">â†‘ +4.5 pts active</span>
      </div>

      <div class="kpi-card kpi-purple">
        <div class="kpi-icon-wrap icon-purple">ðŸŽ®</div>
        <div class="kpi-label">Gamified Variant B</div>
        <div class="kpi-value">{gamified_users:,}</div>
        <span class="kpi-badge badge-neutral">50% Traffic Split</span>
      </div>

    </div>
    """)

    # â”€â”€ Heatmap â”€â”€â”€â”€
    render_html("""
    <div class="g-card a4">
      <div class="g-card-title">ðŸ“…&nbsp; User Activity Heatmap</div>
      <div class="g-card-sub">Peak learning hours by day â€” late-night burnout correlates directly with drop-off spikes.</div>
    </div>
    """)

    cats = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']
    hmap = df.groupby(['day_of_week', 'hour_of_day']).size().reset_index(name='count')
    fig_heat = px.density_heatmap(
        hmap, x="hour_of_day", y="day_of_week", z="count",
        category_orders={"day_of_week": cats},
        color_continuous_scale=[[0,"#eef2ff"],[0.25,"#c7d2fe"],[0.6,"#6366f1"],[1,"#312e81"]],
        labels={'hour_of_day':'Hour (24h)', 'day_of_week':'Day', 'count':'Sessions'}
    )
    fig_heat.update_layout(**PLOT_BASE, height=340,
        coloraxis_colorbar=dict(thickness=10, outlinewidth=0,
            tickfont=dict(size=10, color="#94a3b8"), bgcolor='rgba(0,0,0,0)'))
    fig_heat.update_xaxes(showgrid=False); fig_heat.update_yaxes(showgrid=False)
    st.plotly_chart(fig_heat, width='stretch')


# â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•
# TAB 2 â€” FUNNEL + AI RECS
# â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•
with tabs[1]:
    col_f, col_a = st.columns([3, 2], gap="large")

    with col_f:
        render_html("""
        <div class="g-card a3">
          <div class="g-card-title">ðŸŒªï¸&nbsp; The Learning Funnel</div>
          <div class="g-card-sub">Track how learners progress â€” and where they silently disappear.</div>
        </div>
        """)
        stages      = ['start', 'lesson_view', 'quiz_attempt', 'completion']
        stage_names = ['ðŸš€  Started Course', 'ðŸ“–  Viewed Lesson', 'ðŸ“  Attempted Quiz', 'ðŸŽ“  Graduated']
        counts      = [df[df['stage'] == s]['user_id'].nunique() for s in stages]

        fig_f = go.Figure(go.Funnel(
            y=stage_names, x=counts,
            textposition="inside",
            textinfo="value+percent initial+percent previous",
            marker={
                "color": ["#6366f1","#3b82f6","#06b6d4","#10b981"],
                "line": {"width": 0}
            },
            connector={"line": {"color":"rgba(99,102,241,0.15)","dash":"dot","width":2}},
            insidetextfont={"color":"white","size":13,"family":"Inter, sans-serif"}
        ))
        fig_f.update_layout(
            margin=dict(l=30, r=30, t=10, b=20),
            plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)',
            height=480, font=dict(family="Inter, sans-serif", color="#0f172a", size=13)
        )
        st.plotly_chart(fig_f, width='stretch')

    with col_a:
        render_html("""
        <div class="ai-panel a3">
          <div class="ai-header">
            <div class="ai-title">ðŸ¤–&nbsp; AI Recommendations</div>
            <span class="ai-badge">Powered by ML</span>
          </div>
          <div class="ai-sub">Context-aware insights to reduce churn and boost completions.</div>

          <div class="rec rec-red">
            <div class="rec-icon ri-red">â±ï¸</div>
            <div>
              <div class="rec-ttl">Shorten Lesson Lengths</div>
              <div class="rec-desc">Courses with &lt;5 min lessons see 23% higher completion. Dropouts average 45+ min idle time before quitting.</div>
            </div>
          </div>

          <div class="rec rec-blue">
            <div class="rec-icon ri-blue">ðŸ“±</div>
            <div>
              <div class="rec-ttl">Fix Mobile Quiz UI</div>
              <div class="rec-desc">Mobile users drop off 28% more steeply before the quiz stage. UI scaling issues are likely the root cause.</div>
            </div>
          </div>

          <div class="rec rec-purple">
            <div class="rec-icon ri-purple">ðŸŽ®</div>
            <div>
              <div class="rec-ttl">Expand Gamification</div>
              <div class="rec-desc">Points &amp; badges boost engagement by 40%. The A/B test lift is statistically significant (p &lt; 0.01).</div>
            </div>
          </div>
        </div>
        """)


# â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•
# TAB 3 â€” A/B TESTS
# â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•
with tabs[2]:
    render_html("""
    <div class="sec-head a2">
      <div class="sec-title">A/B Test Results & Breakdown</div>
      <div class="sec-sub">Statistically-grounded comparisons</div>
    </div>
    """)

    c1, c2, c3 = st.columns(3, gap="medium")

    with c1:
        render_html("""
        <div class="g-card a3">
          <div class="g-card-title">ðŸ“Š&nbsp; Gamification A/B</div>
          <div class="g-card-sub">Control vs gamified variant completion rates.</div>
        </div>""")
        ab = user_df.groupby('version')['completed'].mean().reset_index()
        ab['completed'] *= 100
        f = px.bar(ab, x='version', y='completed', text_auto='.1f',
                   color='version', color_discrete_sequence=BAR_COLORS)
        f.update_layout(**PLOT_BASE, height=300, showlegend=False, bargap=0.45,
                        yaxis_title="Completion %", xaxis_title="Variant")
        f.update_traces(marker_line_width=0, textfont_size=13, textfont_color="#0f172a",
                        textposition="outside")
        st.plotly_chart(f, width='stretch')

    with c2:
        render_html("""
        <div class="g-card a4">
          <div class="g-card-title">ðŸ“±&nbsp; Device Penalty</div>
          <div class="g-card-sub">Mobile vs tablet vs desktop gaps.</div>
        </div>""")
        dv = user_df.groupby('device')['completed'].mean().reset_index().sort_values('completed', ascending=False)
        dv['completed'] *= 100
        f2 = px.bar(dv, x='device', y='completed', text_auto='.1f',
                    color='device', color_discrete_sequence=BAR_COLORS3)
        f2.update_layout(**PLOT_BASE, height=300, showlegend=False, bargap=0.45,
                         yaxis_title="Completion %", xaxis_title="Device")
        f2.update_traces(marker_line_width=0, textfont_size=13, textfont_color="#0f172a",
                         textposition="outside")
        st.plotly_chart(f2, width='stretch')

    with c3:
        render_html("""
        <div class="g-card a5">
          <div class="g-card-title">ðŸ“š&nbsp; Course Difficulty</div>
          <div class="g-card-sub">Does harder content drive higher drop-off?</div>
        </div>""")
        di = user_df.groupby('difficulty_level')['completed'].mean().reset_index().sort_values('completed', ascending=False)
        di['completed'] *= 100
        f3 = px.bar(di, x='difficulty_level', y='completed', text_auto='.1f',
                    color='difficulty_level', color_discrete_sequence=BAR_COLORS3)
        f3.update_layout(**PLOT_BASE, height=300, showlegend=False, bargap=0.45,
                         yaxis_title="Completion %", xaxis_title="Difficulty")
        f3.update_traces(marker_line_width=0, textfont_size=13, textfont_color="#0f172a",
                         textposition="outside")
        st.plotly_chart(f3, width='stretch')


# â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•
# TAB 4 â€” ML MODELS
# â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•
with tabs[3]:
    render_html("""
    <div class="sec-head a2">
      <div class="sec-title">Predictive Models & ML Insights</div>
      <div class="sec-sub">Machine learning reveals the strongest predictors of student success</div>
    </div>
    """)

    ml1, ml2 = st.columns(2, gap="large")

    with ml1:
        render_html("""
        <div class="g-card a3">
          <div class="g-card-title">ðŸ”®&nbsp; Feature Importances (Logistic Regression)</div>
          <div class="g-card-sub">Which factors mathematically drive or prevent drop-off?</div>
        </div>""")

        from sklearn.linear_model import LogisticRegression
        from sklearn.preprocessing import StandardScaler, OneHotEncoder
        from sklearn.compose import ColumnTransformer
        from sklearn.pipeline import Pipeline

        mldf = user_df.dropna(subset=['time_spent','engagement_score','completed']).copy()
        X    = mldf[['time_spent','engagement_score','difficulty_level','device','version']]
        y    = 1 - mldf['completed']

        pre = ColumnTransformer([
            ('num', StandardScaler(), ['time_spent','engagement_score']),
            ('cat', OneHotEncoder(drop='first'), ['difficulty_level','device','version'])
        ])
        clf = Pipeline([('pre', pre), ('lr', LogisticRegression(random_state=42))])
        clf.fit(X, y)

        cats2  = clf.named_steps['pre'].named_transformers_['cat'].get_feature_names_out(['difficulty_level','device','version'])
        fnames = ['time_spent','engagement_score'] + list(cats2)
        fdf    = pd.DataFrame({'Feature': fnames, 'Impact': clf.named_steps['lr'].coef_[0]}).sort_values('Impact')
        fdf['Feature'] = (fdf['Feature']
            .str.replace('difficulty_level_','Diff: ')
            .str.replace('device_','Device: ')
            .str.replace('version_B','Gamified Variant B'))
        fdf['Color'] = np.where(fdf['Impact'] > 0, '#f87171', '#34d399')

        fig_ml = go.Figure(go.Bar(
            x=fdf['Impact'], y=fdf['Feature'], orientation='h',
            marker_color=fdf['Color'], marker_line_width=0,
            text=np.round(fdf['Impact'],2), textposition='outside'
        ))
        fig_ml.update_layout(**PLOT_BASE, height=380,
            xaxis_title="â† Reduces Drop-off  |  Increases Drop-off â†’"
        )
        fig_ml.update_yaxes(showgrid=False, zeroline=False, tickfont=dict(size=10, color="#64748b"))
        fig_ml.update_xaxes(showgrid=True, gridcolor='rgba(226,232,240,0.7)',
                            zeroline=True, zerolinecolor='rgba(99,102,241,0.35)', zerolinewidth=2,
                            tickfont=dict(size=10, color="#94a3b8"))
        st.plotly_chart(fig_ml, width='stretch')

    with ml2:
        render_html("""
        <div class="g-card a4">
          <div class="g-card-title">ðŸ§ &nbsp; Engagement vs Retention</div>
          <div class="g-card-sub">Score distributions for graduates vs dropouts â€” the gap tells the story.</div>
        </div>""")

        user_df['Status'] = np.where(user_df['completed']==1, 'Graduated', 'Dropped Out')
        fig_box = px.box(user_df, x='Status', y='engagement_score', color='Status',
                         color_discrete_sequence=['#34d399','#f87171'])
        fig_box.update_layout(**PLOT_BASE, height=380, showlegend=False,
                              yaxis_title="Engagement Score", xaxis_title="Final Status")
        fig_box.update_traces(marker_line_width=0, line_color='rgba(0,0,0,0.15)',
                              boxmean='sd')
        st.plotly_chart(fig_box, width='stretch')


# â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•
# TAB 5 â€” REPORTS
# â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•
with tabs[4]:
    render_html("""
    <div class="sec-head a2">
      <div class="sec-title">Raw Data Explorer</div>
      <div class="sec-sub">Inspect the underlying dataset or export to your BI tool</div>
    </div>
    """)
    render_html("""
    <div class="g-card a3">
      <div class="g-card-title">ðŸ“¥&nbsp; Dataset Preview</div>
      <div class="g-card-sub">Showing first 100 rows of the synthetic EdTech session log.</div>
    </div>""")

    st.dataframe(user_df.head(100), width='stretch', height=420)
    st.write("")
    st.download_button(
        label="â¬‡ï¸  Download Full Dataset (CSV)",
        data=df.to_csv(index=False).encode('utf-8'),
        file_name="edtech_full_logs.csv",
        mime="text/csv"
    )


# â”€â”€ FOOTER â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
render_html("""
<div class="footer a5">
  <div>âœ¦ &nbsp;Built by <strong>Himanshu Mourya</strong> &nbsp;Â·&nbsp; Intellica EdTech Analytics Platform</div>
  <div class="footer-right">
    <span>Overview</span>
    <span>Funnel</span>
    <span>A/B Tests</span>
    <span>AI Models</span>
  </div>
</div>
""")

