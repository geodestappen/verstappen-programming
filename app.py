import streamlit as st
import streamlit.components.v1 as components
import csv
import html
import io
import json
import math
import os
import random
import time
from datetime import date, datetime

# =========================================================
# PAGE SETUP
# =========================================================

st.set_page_config(
    page_title="F1 Student Hub",
    page_icon="🏎️",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# =========================================================
# F1 BACKGROUND + ALL STYLES
# =========================================================

st.markdown("""
<style>

.stApp {
    background:
        radial-gradient(
            circle at 50% 15%,
            #1a1a1a 0%,
            #0d0d0d 45%,
            #030303 100%
        );
}

/* NEON CITY GRID FLOOR */

.neon-grid {
    position: fixed;
    bottom: 0;
    left: 0;
    width: 100%;
    height: 32%;
    z-index: 0;
    pointer-events: none;
    opacity: 0.22;

    background-image:
        linear-gradient(rgba(225, 6, 0, 0.6) 1px, transparent 1px),
        linear-gradient(90deg, rgba(255, 255, 255, 0.35) 1px, transparent 1px);

    background-size: 42px 42px;

    transform: perspective(220px) rotateX(58deg);
    transform-origin: bottom;

    mask-image: linear-gradient(to top, black 0%, transparent 90%);
    -webkit-mask-image: linear-gradient(to top, black 0%, transparent 90%);
}

/* NEON CITY SKYLINE SILHOUETTE */

.neon-skyline {
    position: fixed;
    bottom: 0;
    left: 0;
    width: 100%;
    height: 20%;
    z-index: 0;
    pointer-events: none;
    opacity: 0.55;

    background-repeat: repeat-x;
    background-position: bottom;
    background-size: 768px 100%;

    background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 768 260'%3E%3Crect x='0' y='170' width='50' height='90' fill='%23000000' opacity='0.7'/%3E%3Crect x='64' y='110' width='50' height='150' fill='%23000000' opacity='0.7'/%3E%3Crect x='128' y='190' width='50' height='70' fill='%23000000' opacity='0.7'/%3E%3Crect x='192' y='80' width='50' height='180' fill='%23000000' opacity='0.7'/%3E%3Crect x='256' y='140' width='50' height='120' fill='%23000000' opacity='0.7'/%3E%3Crect x='320' y='60' width='50' height='200' fill='%23000000' opacity='0.7'/%3E%3Crect x='384' y='170' width='50' height='90' fill='%23000000' opacity='0.7'/%3E%3Crect x='448' y='100' width='50' height='160' fill='%23000000' opacity='0.7'/%3E%3Crect x='512' y='150' width='50' height='110' fill='%23000000' opacity='0.7'/%3E%3Crect x='576' y='80' width='50' height='180' fill='%23000000' opacity='0.7'/%3E%3Crect x='640' y='160' width='50' height='100' fill='%23000000' opacity='0.7'/%3E%3Crect x='704' y='110' width='50' height='150' fill='%23000000' opacity='0.7'/%3E%3Crect x='78' y='130' width='4' height='6' fill='%23e10600' opacity='0.6'/%3E%3Crect x='78' y='160' width='4' height='6' fill='%23ffffff' opacity='0.35'/%3E%3Crect x='100' y='140' width='4' height='6' fill='%23e10600' opacity='0.5'/%3E%3Crect x='206' y='100' width='4' height='6' fill='%23ffffff' opacity='0.4'/%3E%3Crect x='206' y='130' width='4' height='6' fill='%23e10600' opacity='0.6'/%3E%3Crect x='228' y='110' width='4' height='6' fill='%23e10600' opacity='0.5'/%3E%3Crect x='334' y='80' width='4' height='6' fill='%23e10600' opacity='0.6'/%3E%3Crect x='334' y='110' width='4' height='6' fill='%23ffffff' opacity='0.35'/%3E%3Crect x='356' y='95' width='4' height='6' fill='%23e10600' opacity='0.5'/%3E%3Crect x='356' y='140' width='4' height='6' fill='%23ffffff' opacity='0.4'/%3E%3Crect x='462' y='115' width='4' height='6' fill='%23ffffff' opacity='0.4'/%3E%3Crect x='462' y='145' width='4' height='6' fill='%23e10600' opacity='0.6'/%3E%3Crect x='484' y='130' width='4' height='6' fill='%23e10600' opacity='0.5'/%3E%3Crect x='590' y='95' width='4' height='6' fill='%23e10600' opacity='0.6'/%3E%3Crect x='590' y='125' width='4' height='6' fill='%23ffffff' opacity='0.35'/%3E%3Crect x='612' y='110' width='4' height='6' fill='%23e10600' opacity='0.5'/%3E%3Crect x='718' y='125' width='4' height='6' fill='%23ffffff' opacity='0.4'/%3E%3Crect x='718' y='155' width='4' height='6' fill='%23e10600' opacity='0.6'/%3E%3C/svg%3E");
}

/* SOFT MOVING SPEED STREAKS */

@keyframes speedStreakMove {
    0% {
        background-position: 0 0;
    }
    100% {
        background-position: -600px 300px;
    }
}

.speed-streaks {
    position: fixed;
    top: 0;
    left: 0;
    width: 100%;
    height: 100%;
    z-index: 0;
    pointer-events: none;

    background:
        repeating-linear-gradient(
            115deg,
            transparent 0px,
            transparent 160px,
            rgba(225, 6, 0, 0.18) 160px,
            rgba(225, 6, 0, 0.18) 163px,
            transparent 163px,
            transparent 320px,
            rgba(255, 255, 255, 0.04) 320px,
            rgba(255, 255, 255, 0.04) 322px,
            transparent 322px,
            transparent 480px
        );

    background-size: 600px 300px;
    animation: speedStreakMove 6s linear infinite;
}

/* SOFT RED CITY GLOW ON THE HORIZON */

.glow-accent {
    position: fixed;
    bottom: -5%;
    left: 50%;
    transform: translateX(-50%);
    width: 140%;
    height: 26%;
    z-index: 0;
    pointer-events: none;

    background: radial-gradient(
        ellipse at center,
        rgba(225, 6, 0, 0.20) 0%,
        rgba(225, 6, 0, 0) 70%
    );

    filter: blur(10px);
}

/* Keep Streamlit content above background */

[data-testid="stAppViewContainer"] {
    position: relative;
    z-index: 10;
}

[data-testid="stMain"] {
    position: relative;
    z-index: 10;
}

/* TOP CHEQUERED FLAG STRIPE (ANIMATED) */

@keyframes checkerMove {
    0% {
        background-position: 0 0, 0 9px, 9px -9px, -9px 0px;
    }
    100% {
        background-position: 180px 0, 180px 9px, 189px -9px, 171px 0px;
    }
}

.f1-racing-stripes {
    position: fixed;
    top: 0;
    left: 0;
    width: 100%;
    height: 10px;
    z-index: 9999;
    pointer-events: none;

    background-color: #1a1a1a;
    background-image:
        linear-gradient(45deg, #e8e8e8 25%, transparent 25%),
        linear-gradient(-45deg, #e8e8e8 25%, transparent 25%),
        linear-gradient(45deg, transparent 75%, #e8e8e8 75%),
        linear-gradient(-45deg, transparent 75%, #e8e8e8 75%);

    background-size: 18px 18px;
    background-position: 0 0, 0 9px, 9px -9px, -9px 0px;

    animation: checkerMove 3s linear infinite;

    box-shadow: 0 0 12px rgba(225, 6, 0, 0.5);
    border-bottom: 1px solid #e10600;
}

/* RED BUTTONS — BIG, GLOSSY, WITH A SHINE SWEEP */

@keyframes idleGlow {
    0%, 100% {
        box-shadow:
            0 4px 0 #6e0300,
            0 10px 22px rgba(225, 6, 0, 0.4);
    }
    50% {
        box-shadow:
            0 4px 0 #6e0300,
            0 12px 30px rgba(225, 6, 0, 0.7),
            0 0 16px rgba(255, 255, 255, 0.18);
    }
}

.stButton > button {
    background: linear-gradient(135deg, #ff2200 0%, #b80500 100%) !important;
    color: white !important;

    border: 2px solid #ff5c48 !important;
    border-radius: 14px !important;

    font-weight: 800 !important;
    font-size: 18px !important;
    letter-spacing: 1.2px;
    text-transform: uppercase;

    min-height: 66px;
    padding: 0 24px;

    position: relative;
    overflow: hidden;

    animation: idleGlow 2.6s ease-in-out infinite;

    transition:
        transform 0.15s ease,
        box-shadow 0.15s ease,
        background 0.3s ease,
        border-color 0.2s ease;
}

/* diagonal shine that sweeps across on hover */

.stButton > button::before {
    content: "";
    position: absolute;
    top: 0;
    left: -75%;
    width: 45%;
    height: 100%;

    background: linear-gradient(
        120deg,
        transparent,
        rgba(255, 255, 255, 0.45),
        transparent
    );

    transform: skewX(-25deg);
    transition: left 0.6s ease;

    border-radius: inherit;
    overflow: hidden;
}

.stButton > button:hover::before {
    left: 130%;
}

/* little checkered-flag badge that pops in on hover */

.stButton > button::after {
    content: "";
    position: absolute;
    top: 6px;
    right: 6px;
    width: 16px;
    height: 16px;

    background-image:
        linear-gradient(45deg, #fff 25%, transparent 25%),
        linear-gradient(-45deg, #fff 25%, transparent 25%),
        linear-gradient(45deg, transparent 75%, #fff 75%),
        linear-gradient(-45deg, transparent 75%, #fff 75%);

    background-color: #000;
    background-size: 4px 4px;
    background-position: 0 0, 0 2px, 2px -2px, -2px 0px;

    border-radius: 50%;
    border: 1px solid rgba(255, 255, 255, 0.5);

    opacity: 0;
    transform: scale(0.4) rotate(-25deg);

    transition: opacity 0.2s ease, transform 0.2s ease;
    pointer-events: none;

    box-shadow: 0 0 8px rgba(0, 0, 0, 0.6);
}

.stButton > button:hover::after {
    opacity: 1;
    transform: scale(1) rotate(0deg);
}

.stButton > button:hover {
    background: linear-gradient(135deg, #ff4326 0%, #d40600 100%) !important;
    color: white !important;

    border-color: #ffffff !important;

    animation: none;

    transform: translateY(-4px) scale(1.03);

    box-shadow:
        0 6px 0 #6e0300,
        0 16px 30px rgba(225, 6, 0, 0.55),
        0 0 20px rgba(255, 255, 255, 0.18);
}

.stButton > button:active {
    animation: none;

    transform: translateY(1px) scale(0.98);

    box-shadow:
        0 2px 0 #6e0300,
        0 5px 12px rgba(225, 6, 0, 0.4);
}

/* CALCULATOR */

.st-key-card_calc {
    max-width: 460px;
    margin-left: auto;
    margin-right: auto;
}

/* keep the 4-column keypad on ONE row, even on phones */

.st-key-card_calc [data-testid="stHorizontalBlock"] {
    flex-wrap: nowrap !important;
    gap: 8px !important;
}

.st-key-card_calc [data-testid="stColumn"],
.st-key-card_calc [data-testid="column"] {
    min-width: 0 !important;
    width: auto !important;
    flex: 1 1 0 !important;
}

.calculator-display {
    background: #111111;

    border: 2px solid #e10600;
    border-radius: 12px;

    padding: 18px 15px;
    margin-bottom: 12px;

    text-align: right;

    color: white;

    font-size: 38px;
    font-weight: bold;

    min-height: 55px;

    overflow: hidden;
    word-break: break-all;
}

.st-key-card_calc .stButton > button {
    width: 100%;
    padding: 0;
    min-height: 70px;

    font-size: 26px;
    font-weight: 800;

    border-radius: 12px;

    animation: none;
}

/* MOBILE */

@media (max-width: 600px) {

    .st-key-card_calc {
        width: 100%;
        padding: 16px 8px;
    }

    .calculator-display {
        font-size: 31px;
        min-height: 48px;
        padding: 14px 12px;
    }

    .st-key-card_calc .stButton > button {
        min-height: 55px;
        font-size: 20px;
    }
}

/* =========================================================
   SHARED "PANEL" LOOK FOR EVERY APP PAGE
   ========================================================= */

.f1-card,
[class*="st-key-card_"] {
    background: linear-gradient(
        160deg,
        rgba(30, 30, 30, 0.75) 0%,
        rgba(10, 10, 10, 0.85) 100%
    );

    border: 1px solid rgba(225, 6, 0, 0.35);
    border-radius: 16px;

    padding: 22px 24px;
    margin-bottom: 18px;

    backdrop-filter: blur(6px);

    box-shadow:
        0 10px 24px rgba(0, 0, 0, 0.45),
        inset 0 1px 0 rgba(255, 255, 255, 0.04);

    position: relative;
    overflow: hidden;
}

.f1-card::before,
[class*="st-key-card_"]::before {
    content: "";
    position: absolute;
    top: 0;
    left: 0;
    width: 100%;
    height: 4px;

    background: linear-gradient(
        90deg,
        #e10600 0%,
        #ffffff 50%,
        #e10600 100%
    );

    opacity: 0.85;
}

.f1-flag-divider {
    height: 6px;
    margin: 18px 0;
    border-radius: 3px;

    background-image:
        linear-gradient(45deg, #fff 25%, transparent 25%),
        linear-gradient(-45deg, #fff 25%, transparent 25%),
        linear-gradient(45deg, transparent 75%, #fff 75%),
        linear-gradient(-45deg, transparent 75%, #fff 75%);

    background-color: #1a1a1a;
    background-size: 12px 12px;
    background-position: 0 0, 0 6px, 6px -6px, -6px 0px;
}

/* GLOWING PAGE TITLES */

h1, h2, h3 {
    text-shadow: 0 0 14px rgba(225, 6, 0, 0.35);
}

/* LABEL CHIPS (used on the profile card) */

.chip-row {
    display: flex;
    flex-wrap: wrap;
    gap: 10px;
    margin-top: 6px;
}

.chip {
    background: rgba(225, 6, 0, 0.14);
    border: 1px solid rgba(225, 6, 0, 0.55);
    border-radius: 999px;

    padding: 8px 16px;

    color: #fff;
    font-weight: 700;
    font-size: 14px;

    white-space: nowrap;
}

/* DRIVER-CARD HEADER (profile) */

.driver-card-header {
    display: flex;
    align-items: center;
    gap: 16px;
    margin-bottom: 8px;
}

.driver-number {
    font-size: 46px;
    font-weight: 900;
    color: #e10600;
    text-shadow: 0 0 18px rgba(225, 6, 0, 0.6);
    line-height: 1;
}

.driver-name {
    font-size: 26px;
    font-weight: 800;
    text-transform: uppercase;
    letter-spacing: 1px;
}

/* GRADE BADGE (grade calculator) */

.grade-badge-wrap {
    display: flex;
    justify-content: center;
    margin: 10px 0 4px 0;
}

.grade-badge {
    width: 110px;
    height: 110px;
    border-radius: 50%;

    display: flex;
    align-items: center;
    justify-content: center;

    font-size: 46px;
    font-weight: 900;

    color: #0a0a0a;

    box-shadow:
        0 0 0 4px rgba(255, 255, 255, 0.15) inset,
        0 8px 22px rgba(0, 0, 0, 0.5);
}

.grade-gold {
    background: radial-gradient(circle at 35% 30%, #fff4c2, #d9a400 70%);
}

.grade-silver {
    background: radial-gradient(circle at 35% 30%, #f5f5f5, #9a9a9a 70%);
}

.grade-bronze {
    background: radial-gradient(circle at 35% 30%, #f0c090, #a15c2b 70%);
}

.grade-red {
    background: radial-gradient(circle at 35% 30%, #ff8a80, #b80500 70%);
    color: #fff;
}

/* FUEL-GAUGE STYLE PROGRESS BARS */

[data-testid="stProgress"] > div > div {
    background: linear-gradient(90deg, #6e0300, #e10600 60%, #ff6a4d) !important;
    box-shadow: 0 0 10px rgba(225, 6, 0, 0.6);
}

[data-testid="stProgress"] {
    background: rgba(255, 255, 255, 0.06);
    border-radius: 8px;
    padding: 2px;
}

/* METRIC CARD (quiz score) */

[data-testid="stMetric"] {
    background: rgba(225, 6, 0, 0.10);
    border: 1px solid rgba(225, 6, 0, 0.4);
    border-radius: 14px;
    padding: 14px 18px;
    text-align: center;
}

[data-testid="stMetricValue"] {
    color: #ffffff !important;
    text-shadow: 0 0 16px rgba(225, 6, 0, 0.6);
}

/* QUIZ ANSWER OPTIONS AS CLICKABLE CARDS */

[data-testid="stRadio"] > div {
    gap: 10px;
}

[data-testid="stRadio"] label {
    background: rgba(255, 255, 255, 0.04);
    border: 1px solid rgba(255, 255, 255, 0.15);
    border-radius: 12px;

    padding: 12px 16px !important;
    margin: 0 !important;
    width: 100%;

    transition: background 0.15s, border-color 0.15s, transform 0.15s;
}

[data-testid="stRadio"] label:hover {
    background: rgba(225, 6, 0, 0.14);
    border-color: rgba(225, 6, 0, 0.6);
    transform: translateX(3px);
}

[data-testid="stRadio"] label:has(input:checked) {
    background: rgba(225, 6, 0, 0.28);
    border-color: #e10600;
    box-shadow: 0 0 12px rgba(225, 6, 0, 0.4);
}

/* TEXT / NUMBER INPUTS TO MATCH THE THEME */

.stTextInput input,
.stNumberInput input,
.stSelectbox [data-baseweb="select"] {
    background-color: #141414 !important;
    color: #fff !important;
    border: 1px solid rgba(225, 6, 0, 0.4) !important;
    border-radius: 10px !important;
}

.stTextInput input:focus,
.stNumberInput input:focus {
    border-color: #e10600 !important;
    box-shadow: 0 0 0 2px rgba(225, 6, 0, 0.25) !important;
}

/* SIDEBAR (PIT LANE ARCADE PANEL) */

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #141414 0%, #0a0a0a 100%);
    border-right: 1px solid rgba(225, 6, 0, 0.35);
}


/* =========================================================
   GUESS THE NUMBER MINIGAME
   ========================================================= */

@keyframes victoryGlow {
    0%, 100% {
        box-shadow: 0 0 18px rgba(255, 210, 74, 0.25), 0 10px 24px rgba(0, 0, 0, 0.5);
    }
    50% {
        box-shadow: 0 0 40px rgba(255, 210, 74, 0.6), 0 10px 24px rgba(0, 0, 0, 0.5);
    }
}

.victory-card,
.dnf-card {
    text-align: center;
    border-radius: 16px;
    padding: 0 20px 24px 20px;
    margin-bottom: 18px;
    overflow: hidden;
}

.victory-card {
    background: linear-gradient(160deg, rgba(70, 52, 0, 0.85) 0%, rgba(10, 10, 10, 0.92) 100%);
    border: 2px solid #d9a400;
    animation: victoryGlow 2.4s ease-in-out infinite;
}

.dnf-card {
    background: linear-gradient(160deg, rgba(70, 0, 0, 0.75) 0%, rgba(10, 10, 10, 0.92) 100%);
    border: 2px solid #e10600;
    box-shadow: 0 0 24px rgba(225, 6, 0, 0.3);
}

.card-flag-strip {
    height: 14px;
    margin: 0 -20px 18px -20px;

    background-color: #1a1a1a;
    background-image:
        linear-gradient(45deg, #e8e8e8 25%, transparent 25%),
        linear-gradient(-45deg, #e8e8e8 25%, transparent 25%),
        linear-gradient(45deg, transparent 75%, #e8e8e8 75%),
        linear-gradient(-45deg, transparent 75%, #e8e8e8 75%);
    background-size: 14px 14px;
    background-position: 0 0, 0 7px, 7px -7px, -7px 0px;
}

.result-title {
    font-size: 30px;
    font-weight: 900;
    letter-spacing: 2px;
    text-transform: uppercase;
    margin-top: 4px;
}

.victory-card .result-title {
    color: #ffd24a;
    text-shadow: 0 0 18px rgba(255, 210, 74, 0.55);
}

.dnf-card .result-title {
    color: #ff5c48;
    text-shadow: 0 0 18px rgba(225, 6, 0, 0.6);
}

.victory-card .driver-number {
    color: #ffd24a;
    text-shadow: 0 0 22px rgba(255, 210, 74, 0.6);
    font-size: 64px;
    margin: 8px 0;
}

.dnf-card .driver-number {
    font-size: 64px;
    margin: 8px 0;
}

.radio-hint {
    background: rgba(225, 6, 0, 0.10);
    border-left: 4px solid #e10600;
    border-radius: 10px;
    padding: 12px 16px;
    margin: 8px 0 12px 0;
    font-weight: 600;
}

.radio-hint.warn {
    background: rgba(255, 210, 74, 0.10);
    border-left-color: #ffd24a;
}

.lap-row {
    display: flex;
    justify-content: space-between;
    gap: 12px;
    padding: 8px 14px;
    margin-bottom: 6px;
    border-radius: 8px;
    background: rgba(255, 255, 255, 0.05);
    font-weight: 600;
}

.lap-row.win {
    background: rgba(255, 210, 74, 0.15);
    border: 1px solid #d9a400;
}

/* ARCADE MENU BUTTONS IN THE SIDEBAR */

[data-testid="stSidebar"] .stButton > button {
    min-height: 54px;
    font-size: 15px;
    padding: 0 12px;
}


/* =========================================================
   NEW: ARCADE DRAWER (small red ">" + smooth slide)
   ========================================================= */

[data-testid="stExpandSidebarButton"],
[data-testid="stSidebarCollapsedControl"] button {
    background: linear-gradient(135deg, #ff2200, #b80500) !important;
    color: #fff !important;
    border: 1px solid #ff5c48 !important;
    border-radius: 10px !important;
    box-shadow: 0 0 14px rgba(225, 6, 0, 0.6);
    animation: none !important;
}

[data-testid="stSidebar"] {
    transition:
        transform 0.55s cubic-bezier(0.22, 1, 0.36, 1),
        margin-left 0.55s cubic-bezier(0.22, 1, 0.36, 1) !important;
}

/* =========================================================
   NEW: TINY EMOJI BUTTONS (top right, task buttons, etc.)
   ========================================================= */

[class*="st-key-top_"] button,
[class*="st-key-mini_"] button,
[data-testid="stPopover"] button {
    min-height: 42px !important;
    width: 46px !important;
    padding: 0 !important;
    font-size: 20px !important;
    border-radius: 12px !important;
    animation: none !important;
    background: linear-gradient(135deg, #ff2200, #b80500) !important;
    border: 2px solid #ff5c48 !important;
    color: #fff !important;
}

[class*="st-key-top_"] button::after,
[class*="st-key-mini_"] button::after {
    display: none !important;
}

[class*="st-key-top_"] {
    display: flex;
    justify-content: flex-end;
}

/* =========================================================
   NEW: RECORD-A-TRANSACTION SLIDE-OUT PANEL
   ========================================================= */

@keyframes slideOut {
    from {
        opacity: 0;
        transform: translateX(90px) scaleY(0.55);
    }
    to {
        opacity: 1;
        transform: none;
    }
}

.st-key-card_record {
    transform-origin: top right;
    animation: slideOut 0.6s cubic-bezier(0.22, 1, 0.36, 1);
    border-color: rgba(255, 210, 74, 0.55) !important;
}

/* =========================================================
   NEW: PIT WALL (MONEY DASHBOARD)
   ========================================================= */

.mm-board {
    display: flex;
    gap: 10px;
    flex-wrap: wrap;
}

.mm-tile {
    flex: 1 1 130px;
    background: #0b0b0b;
    border: 1px solid rgba(225, 6, 0, 0.5);
    border-left: 5px solid #e10600;
    border-radius: 12px;
    padding: 10px 14px;
}

.mm-tile small {
    display: block;
    letter-spacing: 1.5px;
    text-transform: uppercase;
    font-size: 10px;
    opacity: 0.7;
}

.mm-tile b {
    display: block;
    font-size: 21px;
    font-weight: 900;
    margin-top: 2px;
    font-family: "Courier New", monospace;
}

.mm-tile.in { border-left-color: #35d94a; }
.mm-tile.in b { color: #7dffa0; }
.mm-tile.out { border-left-color: #e10600; }
.mm-tile.out b { color: #ff7a6b; }
.mm-tile.bal { border-left-color: #ffd24a; }
.mm-tile.bal b { color: #ffd24a; }
.mm-tile.neg b { color: #ff3b1f; }

.fuel {
    height: 12px;
    margin-top: 10px;
    border-radius: 7px;
    background: #1c1c1c;
    border: 1px solid #333;
    overflow: hidden;
}

.fuel > div {
    height: 100%;
    background: linear-gradient(90deg, #6e0300, #e10600 55%, #ffd24a);
    transition: width 0.6s ease;
}

.fuel-lbl {
    font-size: 11px;
    opacity: 0.75;
    letter-spacing: 1px;
    margin-top: 4px;
    text-transform: uppercase;
}

/* TRANSACTION + TASK ROWS */

.tx-row,
.todo-row {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 10px;
    padding: 10px 14px;
    margin-bottom: 6px;
    border-radius: 10px;
    background: rgba(255, 255, 255, 0.05);
    font-weight: 600;
    border-left: 5px solid #e10600;
}

.tx-row.in { border-left-color: #35d94a; }

.tx-row .amt {
    font-family: "Courier New", monospace;
    font-weight: 900;
    white-space: nowrap;
}

.tx-row.in .amt { color: #7dffa0; }
.tx-row.out .amt { color: #ff7a6b; }

.tx-row small {
    display: block;
    opacity: 0.65;
    font-weight: 500;
}

.todo-row.done {
    border-left-color: #35d94a;
    background: rgba(53, 217, 74, 0.10);
}

.todo-row.done span {
    text-decoration: line-through;
    opacity: 0.6;
}

</style>

<div class="f1-racing-stripes"></div>
<div class="neon-grid"></div>
<div class="glow-accent"></div>
<div class="neon-skyline"></div>
<div class="speed-streaks"></div>

""", unsafe_allow_html=True)


# =========================================================
# F1 DRIVER FUN FACTS
# =========================================================

FUN_FACTS = [
    "Lewis Hamilton holds the record for the most pole positions "
    "in Formula 1 history.",

    "Michael Schumacher won seven Formula 1 World Championships "
    "over his career.",

    "Max Verstappen became the youngest driver ever to start an "
    "F1 race, at just 17 years old.",

    "Niki Lauda survived a horrific fiery crash in 1976 and "
    "returned to racing only six weeks later.",

    "Juan Manuel Fangio won five World Championships in the "
    "1950s, a record that stood for decades.",

    "Kimi Räikkönen earned the nickname 'The Iceman' for his "
    "famously cool, unbothered radio messages.",

    "Sebastian Vettel won four consecutive World Championships "
    "with Red Bull from 2010 to 2013.",

    "Nigel Mansell is the only driver to have held the F1 World "
    "Championship and the IndyCar title at the same time.",

    "Alain Prost was nicknamed 'The Professor' for his precise, "
    "calculated approach to racing.",

    "Daniel Ricciardo is famous for celebrating race wins by "
    "drinking champagne out of his own shoe — the 'shoey'.",

    "Ayrton Senna and Alain Prost's rivalry in the late 1980s is "
    "considered one of the fiercest in F1 history.",

    "Jenson Button won the 2009 World Championship driving for "
    "Brawn GP, a team that only existed for one season.",

    "Fernando Alonso won back-to-back World Championships in "
    "2005 and 2006 with Renault.",

    "The reigning World Champion is entitled to race with the "
    "number 1, but can choose to keep their permanent number instead.",

    "Monaco-born Charles Leclerc took his first F1 pole position "
    "at the 2019 Bahrain Grand Prix.",
]


# =========================================================
# PIT STOP TETRIS (game code, shown on its own page)
# =========================================================

TETRIS_HTML = """
<div style="text-align:center; font-family:Arial, sans-serif;
     background:#0a0a0a; padding:10px; border-radius:12px;
     border:1px solid rgba(225,6,0,0.45);
     box-shadow:0 0 18px rgba(225,6,0,0.15);">

    <div style="color:#e10600; font-weight:800; letter-spacing:1px;
         margin-bottom:4px; text-transform:uppercase; font-size:13px;">
        🏁 Pit Stop Tetris
    </div>

    <div id="tetris-score" style="color:#fff; font-weight:700;
         margin-bottom:8px; font-size:13px;">
        Score: 0
    </div>

    <canvas id="tetris-canvas" style="background:#000;
        border:2px solid #e10600; border-radius:8px;
        outline:none; cursor:pointer;"></canvas>

    <div style="color:#aaa; font-size:10px; margin-top:8px; line-height:1.5;">
        Click the board, then:<br>
        ⬅️➡️ move &nbsp; ⬆️ rotate<br>
        ⬇️ soft drop &nbsp; Space hard drop
    </div>

    <button id="tetris-restart" style="margin-top:8px;
        background:linear-gradient(135deg,#ff2200,#b80500); color:#fff;
        border:1px solid #ff5c48; border-radius:8px; padding:6px 14px;
        font-weight:700; cursor:pointer;">
        🔄 Restart
    </button>
</div>

<script>
(function () {

    class BlockGame {

        constructor(canvasId, scoreId) {

            this.canvas = document.getElementById(canvasId);
            this.ctx = this.canvas.getContext('2d');

            this.cols = 10;
            this.rows = 20;
            this.cell = 16;

            this.canvas.width = this.cols * this.cell;
            this.canvas.height = this.rows * this.cell;

            this.scoreEl = document.getElementById(scoreId);

            this.palette = [
                null, '#e10600', '#ffffff', '#ff6a4d',
                '#7a0000', '#e6e6e6', '#b0b0b0', '#ff3b1f'
            ];

            this.shapes = {
                I: [[0,0,0,0],[1,1,1,1],[0,0,0,0],[0,0,0,0]],
                O: [[2,2],[2,2]],
                T: [[0,3,0],[3,3,3],[0,0,0]],
                S: [[0,4,4],[4,4,0],[0,0,0]],
                Z: [[5,5,0],[0,5,5],[0,0,0]],
                J: [[6,0,0],[6,6,6],[0,0,0]],
                L: [[0,0,7],[7,7,7],[0,0,0]]
            };

            this.dropTimer = 0;
            this.dropDelay = 550;
            this.lastTick = 0;
            this.started = false;

            this.reset();
            this.bindKeys();

            requestAnimationFrame(this.loop.bind(this));
        }

        reset() {
            this.grid = Array.from(
                {length: this.rows},
                () => new Array(this.cols).fill(0)
            );
            this.score = 0;
            this.gameOver = false;
            this.updateScore();
            this.spawn();
        }

        spawn() {
            const keys = Object.keys(this.shapes);
            const key = keys[(Math.random() * keys.length) | 0];

            this.shape = this.shapes[key].map(row => row.slice());
            this.pos = {
                x: ((this.cols / 2) | 0) - ((this.shape[0].length / 2) | 0),
                y: -1
            };

            if (this.collides(this.shape, this.pos)) {
                this.gameOver = true;
            }
        }

        collides(shape, pos) {
            for (let y = 0; y < shape.length; y++) {
                for (let x = 0; x < shape[y].length; x++) {
                    if (!shape[y][x]) continue;

                    const gx = pos.x + x;
                    const gy = pos.y + y;

                    if (gx < 0 || gx >= this.cols || gy >= this.rows) {
                        return true;
                    }

                    if (gy >= 0 && this.grid[gy][gx]) {
                        return true;
                    }
                }
            }
            return false;
        }

        lock() {
            let overflow = false;

            this.shape.forEach((row, y) => {
                row.forEach((val, x) => {
                    if (val) {
                        const gy = this.pos.y + y;
                        const gx = this.pos.x + x;
                        if (gy >= 0) this.grid[gy][gx] = val;
                        else overflow = true;
                    }
                });
            });

            if (overflow) {
                this.gameOver = true;
                return;
            }

            this.clearRows();
            this.spawn();
        }

        clearRows() {
            let cleared = 0;

            for (let y = this.rows - 1; y >= 0; y--) {
                if (this.grid[y].every(v => v !== 0)) {
                    this.grid.splice(y, 1);
                    this.grid.unshift(new Array(this.cols).fill(0));
                    cleared++;
                    y++;
                }
            }

            if (cleared > 0) {
                const table = [0, 10, 30, 50, 80];
                this.score += table[cleared] || cleared * 20;
                this.updateScore();
            }
        }

        move(dx) {
            const next = {x: this.pos.x + dx, y: this.pos.y};
            if (!this.collides(this.shape, next)) this.pos = next;
        }

        softDrop() {
            const next = {x: this.pos.x, y: this.pos.y + 1};

            if (!this.collides(this.shape, next)) {
                this.pos = next;
            } else {
                this.lock();
            }

            this.dropTimer = 0;
        }

        hardDrop() {
            while (!this.collides(this.shape, {x: this.pos.x, y: this.pos.y + 1})) {
                this.pos.y++;
            }
            this.lock();
            this.dropTimer = 0;
        }

        rotate() {
            const rotated = this.shape[0].map(
                (_, i) => this.shape.map(row => row[i]).reverse()
            );

            if (!this.collides(rotated, this.pos)) {
                this.shape = rotated;
                return;
            }

            for (const shift of [1, -1, 2, -2]) {
                const test = {x: this.pos.x + shift, y: this.pos.y};
                if (!this.collides(rotated, test)) {
                    this.shape = rotated;
                    this.pos = test;
                    return;
                }
            }
        }

        bindKeys() {
            this.canvas.setAttribute('tabindex', '0');

            this.canvas.addEventListener('click', () => {
                this.canvas.focus();
                this.started = true;
            });

            this.canvas.addEventListener('keydown', (e) => {
                if (this.gameOver) return;

                this.started = true;

                if (e.code === 'ArrowLeft') { e.preventDefault(); this.move(-1); }
                else if (e.code === 'ArrowRight') { e.preventDefault(); this.move(1); }
                else if (e.code === 'ArrowDown') { e.preventDefault(); this.softDrop(); }
                else if (e.code === 'ArrowUp') { e.preventDefault(); this.rotate(); }
                else if (e.code === 'Space') { e.preventDefault(); this.hardDrop(); }
            });
        }

        updateScore() {
            this.scoreEl.innerText = 'Score: ' + this.score;
        }

        drawCell(x, y, color) {
            const c = this.cell;
            this.ctx.fillStyle = color;
            this.ctx.fillRect(x * c, y * c, c, c);
            this.ctx.strokeStyle = 'rgba(0,0,0,0.5)';
            this.ctx.strokeRect(x * c, y * c, c, c);
        }

        render() {
            this.ctx.fillStyle = '#0a0a0a';
            this.ctx.fillRect(0, 0, this.canvas.width, this.canvas.height);

            for (let y = 0; y < this.rows; y++) {
                for (let x = 0; x < this.cols; x++) {
                    if (this.grid[y][x]) {
                        this.drawCell(x, y, this.palette[this.grid[y][x]]);
                    }
                }
            }

            this.shape.forEach((row, y) => {
                row.forEach((val, x) => {
                    if (val && this.pos.y + y >= 0) {
                        this.drawCell(
                            this.pos.x + x,
                            this.pos.y + y,
                            this.palette[val]
                        );
                    }
                });
            });

            if (!this.started && !this.gameOver) {
                this.ctx.fillStyle = 'rgba(0,0,0,0.55)';
                this.ctx.fillRect(0, 0, this.canvas.width, this.canvas.height);
                this.ctx.fillStyle = '#ffffff';
                this.ctx.font = 'bold 12px Arial';
                this.ctx.textAlign = 'center';
                this.ctx.fillText(
                    'CLICK TO START',
                    this.canvas.width / 2,
                    this.canvas.height / 2
                );
            }

            if (this.gameOver) {
                this.ctx.fillStyle = 'rgba(0,0,0,0.7)';
                this.ctx.fillRect(0, 0, this.canvas.width, this.canvas.height);
                this.ctx.fillStyle = '#e10600';
                this.ctx.font = 'bold 13px Arial';
                this.ctx.textAlign = 'center';
                this.ctx.fillText(
                    'GAME OVER',
                    this.canvas.width / 2,
                    this.canvas.height / 2
                );
            }
        }

        loop(ts) {
            if (this.started && !this.gameOver) {
                const delta = ts - this.lastTick;
                this.lastTick = ts;
                this.dropTimer += delta;

                if (this.dropTimer > this.dropDelay) {
                    this.softDrop();
                }
            } else {
                this.lastTick = ts;
            }

            this.render();
            requestAnimationFrame(this.loop.bind(this));
        }
    }

    const game = new BlockGame('tetris-canvas', 'tetris-score');

    document.getElementById('tetris-restart').addEventListener(
        'click',
        function () { game.reset(); }
    );

})();
</script>
"""

# (the sidebar arcade menu is built by render_arcade_sidebar() near the bottom)


# =========================================================
# SESSION STATE
# =========================================================

if "page" not in st.session_state:
    st.session_state.page = "home"

# GUESS THE NUMBER STATE

if "gtn_stage" not in st.session_state:
    st.session_state.gtn_stage = "setup"          # setup | play | won | lost
    st.session_state.gtn_difficulty = "Normal"
    st.session_state.gtn_total_guesses = 10

# =========================================================
# CALCULATOR STATE
# =========================================================

if "calc_display" not in st.session_state:
    st.session_state.calc_display = "0"

if "calc_first_number" not in st.session_state:
    st.session_state.calc_first_number = None

if "calc_operator" not in st.session_state:
    st.session_state.calc_operator = None

if "calc_new_number" not in st.session_state:
    st.session_state.calc_new_number = True


# =========================================================
# CALCULATOR FUNCTIONS
# =========================================================

def format_result(number):

    if number is None:
        return "0"

    if math.isfinite(number) and number.is_integer():
        return str(int(number))

    return str(round(number, 10))


def calculate_result(first, second, operator):

    if operator == "+":
        return first + second

    if operator == "−":
        return first - second

    if operator == "×":
        return first * second

    if operator == "÷":

        if second == 0:
            return None

        return first / second

    return second


def press_number(number):

    if st.session_state.calc_new_number:

        st.session_state.calc_display = number
        st.session_state.calc_new_number = False

    else:

        if st.session_state.calc_display == "0":
            st.session_state.calc_display = number

        else:
            st.session_state.calc_display += number


def press_decimal():

    if st.session_state.calc_new_number:

        st.session_state.calc_display = "0."
        st.session_state.calc_new_number = False

    elif "." not in st.session_state.calc_display:

        st.session_state.calc_display += "."


def press_operator(operator):

    if st.session_state.calc_display == "Error":
        return

    current = float(st.session_state.calc_display)

    # Changed your mind about the operator (e.g. "5 +" then "×")?
    # Just swap it - don't calculate 5 + 5 by accident.

    if (
        st.session_state.calc_first_number is not None
        and st.session_state.calc_operator is not None
        and st.session_state.calc_new_number
    ):
        st.session_state.calc_operator = operator
        return

    if st.session_state.calc_first_number is not None:

        result = calculate_result(
            st.session_state.calc_first_number,
            current,
            st.session_state.calc_operator
        )

        if result is None:

            st.session_state.calc_display = "Error"
            st.session_state.calc_first_number = None
            st.session_state.calc_operator = None
            st.session_state.calc_new_number = True

            return

        st.session_state.calc_display = format_result(result)
        st.session_state.calc_first_number = result

    else:

        st.session_state.calc_first_number = current

    st.session_state.calc_operator = operator
    st.session_state.calc_new_number = True


def press_equals():

    if (
        st.session_state.calc_first_number is None
        or st.session_state.calc_operator is None
    ):
        return

    second = float(st.session_state.calc_display)

    result = calculate_result(
        st.session_state.calc_first_number,
        second,
        st.session_state.calc_operator
    )

    if result is None:

        st.session_state.calc_display = "Error"

    else:

        st.session_state.calc_display = format_result(result)

    st.session_state.calc_first_number = None
    st.session_state.calc_operator = None
    st.session_state.calc_new_number = True


def clear_calculator():

    st.session_state.calc_display = "0"
    st.session_state.calc_first_number = None
    st.session_state.calc_operator = None
    st.session_state.calc_new_number = True


def delete_number():

    if st.session_state.calc_display == "Error":
        clear_calculator()
        return

    if len(st.session_state.calc_display) <= 1:

        st.session_state.calc_display = "0"

    else:

        st.session_state.calc_display = (
            st.session_state.calc_display[:-1]
        )

        if st.session_state.calc_display == "-":
            st.session_state.calc_display = "0"


def plus_minus():

    if st.session_state.calc_display in ("0", "Error"):
        return

    if st.session_state.calc_display.startswith("-"):

        st.session_state.calc_display = (
            st.session_state.calc_display[1:]
        )

    else:

        st.session_state.calc_display = (
            "-" + st.session_state.calc_display
        )


def percentage():

    if st.session_state.calc_display == "Error":
        return

    number = float(st.session_state.calc_display) / 100

    st.session_state.calc_display = format_result(number)
    st.session_state.calc_new_number = True


# =========================================================
# SHARED HELPERS
# =========================================================

def card(name):
    """
    A real Streamlit container styled like an F1 panel.

    (Opening a <div> in one st.markdown() and closing it in another does NOT
    wrap the widgets in between, so containers are used instead.)
    """

    return st.container(key=f"card_{name}")


def goto_page(page):

    st.session_state.page = page


def back_to_home_button():

    st.divider()

    st.button(
        "⬅️ Back to Home",
        use_container_width=True,
        on_click=goto_page,
        args=("home",)
    )


def section_label(text):

    st.markdown(
        f'<div style="font-weight:800; font-size:16px; color:#e10600; '
        f'text-transform:uppercase; letter-spacing:1px; '
        f'margin-bottom:4px;">{text}</div>',
        unsafe_allow_html=True
    )


# =========================================================
# HOME PAGE (rotating fun facts, emoji buttons top right)
# =========================================================

FACT_ROTATOR_HTML = """
<div style="font-family:Arial,sans-serif; color:#fff; padding:18px 22px;
     border-radius:16px; border:1px solid rgba(225,6,0,.35);
     background:linear-gradient(160deg,rgba(30,30,30,.9),rgba(10,10,10,.95));
     box-shadow:0 10px 24px rgba(0,0,0,.45); position:relative; overflow:hidden;">

  <div style="position:absolute; top:0; left:0; width:100%; height:4px;
       background:linear-gradient(90deg,#e10600,#fff,#e10600);"></div>

  <div style="letter-spacing:2px; opacity:.75; text-transform:uppercase;
       font-size:12px; color:#e10600; font-weight:800; margin-top:4px;">
      🏎️ F1 Driver Fun Fact
  </div>

  <div id="fact" style="font-size:16px; margin-top:8px; min-height:48px;
       transition:opacity .6s ease;"></div>

  <div style="height:3px; margin-top:10px; background:#222;
       border-radius:2px; overflow:hidden;">
    <div id="bar" style="height:100%; width:0; background:#e10600;"></div>
  </div>
</div>

<script>
const FACTS = __FACTS__;
const EVERY = 6000;
let i = Math.floor(Math.random() * FACTS.length);
const el = document.getElementById('fact');
const bar = document.getElementById('bar');

function nextFact() {
    el.style.opacity = 0;
    setTimeout(function () {
        el.textContent = FACTS[i];
        i = (i + 1) % FACTS.length;
        el.style.opacity = 1;
        bar.style.transition = 'none';
        bar.style.width = '0';
        requestAnimationFrame(function () {
            requestAnimationFrame(function () {
                bar.style.transition = 'width ' + (EVERY - 700) + 'ms linear';
                bar.style.width = '100%';
            });
        });
    }, 600);
}

nextFact();
setInterval(nextFact, EVERY);
</script>
"""


def home_page():

    # small emoji-only shortcuts, top right

    _, top1, top2 = st.columns([12, 1, 1])

    top1.button(
        "🧮",
        key="top_calc",
        on_click=goto_page,
        args=("calculator",),
        help="Calculator"
    )

    top2.button(
        "👤",
        key="top_profile",
        on_click=goto_page,
        args=("profile",),
        help="My Profile"
    )

    st.title("🏎️ F1 Student Hub")

    st.write(
        "Your F1-themed student website for quizzes, grades, tasks and "
        "money. Open the Pit Lane Arcade with the **>** at the top left."
    )

    st.divider()

    st.subheader("🏁 Choose an App")

    col1, col2 = st.columns(2)

    with col1:

        st.button(
            "🏆 Quiz Master",
            use_container_width=True,
            on_click=goto_page,
            args=("quiz_setup",)
        )

        st.button(
            "✅ To Do List",
            use_container_width=True,
            on_click=goto_page,
            args=("todo",)
        )

    with col2:

        st.button(
            "📊 Grade Calculator",
            use_container_width=True,
            on_click=goto_page,
            args=("grades",)
        )

        st.button(
            "💰 Student Money Manager",
            use_container_width=True,
            on_click=goto_page,
            args=("money",)
        )

    st.markdown('<div class="f1-flag-divider"></div>', unsafe_allow_html=True)

    components.html(
        FACT_ROTATOR_HTML.replace("__FACTS__", json.dumps(FUN_FACTS)),
        height=140
    )


# =========================================================
# PROFILE PAGE
# =========================================================

def profile_page():

    st.title("👤 My Profile")

    with card("profile"):

        st.write("Fill in your information below!")

        name = st.text_input("Name").strip()

        age = st.number_input(
            "Age",
            min_value=1,
            max_value=100,
            step=1
        )

        school = st.text_input("School").strip()
        subject = st.text_input("Favorite subject").strip()
        hobby = st.text_input("Favorite hobby").strip()

        if st.button(
            "✨ Create My Profile",
            use_container_width=True
        ):

            if name and school and subject and hobby:

                st.session_state.profile = {
                    "name": name,
                    "age": int(age),
                    "school": school,
                    "subject": subject,
                    "hobby": hobby
                }

            else:

                st.session_state.pop("profile", None)

                st.warning(
                    "Please fill in all the information."
                )

    # The profile lives in session state so it doesn't vanish the moment
    # you touch another widget. Text is escaped so "<" can't break the card.

    profile = st.session_state.get("profile")

    if profile:

        st.success("Profile created!")

        st.markdown(
            f"""
            <div class="f1-card">
                <div class="driver-card-header">
                    <div class="driver-number">#{profile["age"]:02d}</div>
                    <div class="driver-name">{html.escape(profile["name"])}</div>
                </div>
                <div class="f1-flag-divider"></div>
                <div class="chip-row">
                    <div class="chip">🏫 {html.escape(profile["school"])}</div>
                    <div class="chip">📚 {html.escape(profile["subject"])}</div>
                    <div class="chip">🎮 {html.escape(profile["hobby"])}</div>
                    <div class="chip">🎂 Age {profile["age"]}</div>
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

    back_to_home_button()


# =========================================================
# CALCULATOR PAGE
# =========================================================

def handle_calc_key(key):

    if key.isdigit():
        press_number(key)

    elif key == ".":
        press_decimal()

    elif key in ["+", "−", "×", "÷"]:
        press_operator(key)

    elif key == "=":
        press_equals()

    elif key == "AC":
        clear_calculator()

    elif key == "⌫":
        delete_number()

    elif key == "±":
        plus_minus()

    elif key == "%":
        percentage()


def calculator_page():

    st.title("🧮 Pit Lane Calculator")

    with card("calc"):

        # OPERATOR STATUS BADGE

        if st.session_state.calc_operator is not None:

            st.markdown(
                f"""
                <div class="chip-row" style="margin-bottom: 10px;">
                    <div class="chip">
                        {format_result(st.session_state.calc_first_number)}
                        {st.session_state.calc_operator}
                    </div>
                </div>
                """,
                unsafe_allow_html=True
            )

        # DISPLAY

        st.markdown(
            f"""
            <div class="calculator-display">
                {st.session_state.calc_display}
            </div>
            """,
            unsafe_allow_html=True
        )

        # KEYPAD (buttons use callbacks, so the display above is always
        # drawn from the already-updated state)

        rows = [
            ["AC", "±", "%", "÷"],
            ["7", "8", "9", "×"],
            ["4", "5", "6", "−"],
            ["1", "2", "3", "+"],
            ["0", ".", "⌫", "="]
        ]

        for row_number, row in enumerate(rows):

            cols = st.columns(4)

            for column_number, key in enumerate(row):

                with cols[column_number]:

                    st.button(
                        key,
                        key=f"calc_{row_number}_{column_number}",
                        use_container_width=True,
                        on_click=handle_calc_key,
                        args=(key,)
                    )

    back_to_home_button()


# =========================================================
# GRADE CALCULATOR
# =========================================================

def grades_page():

    st.title("📊 Grade Calculator")

    with card("grades"):

        st.write("Enter your subjects and marks.")

        number_of_subjects = int(
            st.number_input(
                "Number of subjects",
                min_value=1,
                max_value=10,
                value=5,
                step=1
            )
        )

        total = 0

        for i in range(number_of_subjects):

            col1, col2 = st.columns(2)

            with col1:

                st.text_input(
                    f"Subject {i + 1}",
                    key=f"subject_{i}"
                )

            with col2:

                mark = st.number_input(
                    f"Mark {i + 1}",
                    min_value=0,
                    max_value=100,
                    value=0,
                    key=f"mark_{i}"
                )

            total += mark

        calculate = st.button(
            "📈 Calculate Grades",
            use_container_width=True
        )

    if calculate:

        average = total / number_of_subjects

        if average >= 90:

            grade = "A"
            badge_class = "grade-gold"
            podium = "🥇"
            message = "Excellent work! Pole position!"

        elif average >= 80:

            grade = "B"
            badge_class = "grade-silver"
            podium = "🥈"
            message = "Great job! Solid podium finish!"

        elif average >= 70:

            grade = "C"
            badge_class = "grade-bronze"
            podium = "🥉"
            message = "Good work! Points finish!"

        elif average >= 60:

            grade = "D"
            badge_class = "grade-red"
            podium = "🏁"
            message = "Keep practicing! Just outside the points."

        else:

            grade = "F"
            badge_class = "grade-red"
            podium = "🔧"
            message = "Back to the garage — keep studying, don't give up!"

        st.markdown(
            f"""
            <div class="f1-card">
                <div style="text-align:center;">
                    <div style="font-size:15px; letter-spacing:2px; opacity:0.75; text-transform:uppercase;">
                        Race Result
                    </div>
                    <div class="grade-badge-wrap">
                        <div class="grade-badge {badge_class}">{grade}</div>
                    </div>
                    <div style="font-size:22px; font-weight:800; margin-top:6px;">
                        {podium} {average:.1f}% average
                    </div>
                    <div style="opacity:0.85; margin-top:4px;">
                        {message}
                    </div>
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

        st.progress(min(average / 100, 1.0))

        st.divider()

        st.subheader("🎮 Terraria Tip")

        st.info("Build a safe base before exploring dangerous areas!")

    back_to_home_button()


# =========================================================
# QUIZ SETUP
# =========================================================

def quiz_setup_page():

    st.title("🏆 F1 Quiz Master")

    st.write("Create your own quiz!")

    number_of_questions = int(
        st.number_input(
            "Number of questions",
            min_value=1,
            max_value=20,
            value=5,
            step=1
        )
    )

    questions = []

    for i in range(number_of_questions):

        with card(f"setup_{i}"):

            section_label(f"🏁 Question {i + 1}")

            question = st.text_input(
                "Question",
                key=f"quiz_question_{i}"
            )

            choices = [
                st.text_input(
                    f"Choice {j + 1}",
                    key=f"quiz_choice_{i}_{j}"
                )
                for j in range(4)
            ]

            correct = st.selectbox(
                "Correct answer",
                [1, 2, 3, 4],
                key=f"quiz_correct_{i}"
            )

        questions.append({
            "question": question.strip(),
            "choices": [c.strip() for c in choices],
            "correct": correct - 1
        })

    if st.button(
        "🏁 Start Quiz",
        use_container_width=True
    ):

        valid = all(
            q["question"] and all(q["choices"])
            for q in questions
        )

        if valid:

            # forget radio selections left over from an earlier quiz

            for key in [
                k for k in st.session_state
                if str(k).startswith("answer_")
            ]:
                del st.session_state[key]

            st.session_state.quiz_questions = questions
            st.session_state.quiz_answers = [None] * len(questions)
            st.session_state.quiz_current = 0
            st.session_state.quiz_finished = False
            st.session_state.page = "quiz"

            st.rerun()

        else:

            st.warning(
                "Please fill in every question and choice."
            )

    back_to_home_button()


# =========================================================
# QUIZ PAGE
# =========================================================

def quiz_step(delta):

    st.session_state.quiz_current += delta


def quiz_finish():

    st.session_state.quiz_finished = True
    st.session_state.page = "quiz_results"


def quiz_page():

    questions = st.session_state.quiz_questions
    current = st.session_state.quiz_current
    question = questions[current]

    st.title("🏎️ F1 Quiz")

    st.progress((current + 1) / len(questions))

    with card("quiz"):

        st.markdown(
            f'<div style="letter-spacing:2px; opacity:0.7; '
            f'text-transform:uppercase; font-size:13px;">'
            f'Lap {current + 1} of {len(questions)}</div>',
            unsafe_allow_html=True
        )

        st.markdown(
            f'<div style="font-size:22px; font-weight:800; margin:6px 0 16px 0;">'
            f'{html.escape(question["question"])}</div>',
            unsafe_allow_html=True
        )

        current_answer = st.session_state.quiz_answers[current]

        # The radio works with the choice NUMBER (0-3), not its text, so two
        # choices with identical text can no longer be mixed up.

        selected = st.radio(
            "Choose an answer:",
            options=[0, 1, 2, 3],
            format_func=lambda i: question["choices"][i],
            index=current_answer,
            key=f"answer_{current}"
        )

        if selected is not None:
            st.session_state.quiz_answers[current] = selected

    last_question = current == len(questions) - 1

    if last_question:

        unanswered = st.session_state.quiz_answers.count(None)

        if unanswered:
            st.caption(f"⚠️ {unanswered} question(s) still unanswered.")

    col1, col2, col3 = st.columns(3)

    with col1:

        if current > 0:

            st.button(
                "⬅️ Previous",
                use_container_width=True,
                on_click=quiz_step,
                args=(-1,)
            )

    with col2:

        if not last_question:

            st.button(
                "Next ➡️",
                use_container_width=True,
                on_click=quiz_step,
                args=(1,)
            )

    with col3:

        if last_question:

            st.button(
                "🏁 Finish",
                use_container_width=True,
                on_click=quiz_finish
            )


# =========================================================
# QUIZ RESULTS
# =========================================================

def quiz_results_page():

    st.title("🏆 Quiz Results")

    questions = st.session_state.quiz_questions
    answers = st.session_state.quiz_answers

    score = sum(
        1 for i, q in enumerate(questions)
        if answers[i] == q["correct"]
    )

    percentage = (score / len(questions)) * 100

    if percentage >= 90:

        podium = "🥇"
        podium_msg = "P1! A flawless race!"

    elif percentage >= 70:

        podium = "🥈"
        podium_msg = "P2! A strong result!"

    elif percentage >= 50:

        podium = "🥉"
        podium_msg = "P3! On the podium!"

    else:

        podium = "🏁"
        podium_msg = "You crossed the finish line — try again for a better time!"

    st.markdown(
        f"""
        <div class="f1-card" style="text-align:center;">
            <div style="font-size:52px;">{podium}</div>
            <div style="font-size:22px; font-weight:800; margin-top:4px;">
                {podium_msg}
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    col1, col2 = st.columns(2)

    with col1:
        st.metric("Score", f"{score}/{len(questions)}")

    with col2:
        st.metric("Accuracy", f"{percentage:.0f}%")

    st.progress(percentage / 100)

    st.markdown('<div class="f1-flag-divider"></div>', unsafe_allow_html=True)

    for i, question in enumerate(questions):

        user_answer = answers[i]
        correct_answer = question["correct"]

        with card(f"result_{i}"):

            st.write(f"**{i + 1}. {question['question']}**")

            if user_answer == correct_answer:

                st.success(
                    f"Correct: {question['choices'][correct_answer]}"
                )

            else:

                st.error(
                    f"Correct answer: "
                    f"{question['choices'][correct_answer]}"
                )

                if user_answer is None:
                    st.write("Your answer: *(no answer)*")
                else:
                    st.write(
                        f"Your answer: {question['choices'][user_answer]}"
                    )

    st.divider()

    st.button(
        "🔄 Take Another Quiz",
        use_container_width=True,
        on_click=goto_page,
        args=("quiz_setup",)
    )

    st.button(
        "🏠 Back to Home",
        use_container_width=True,
        on_click=goto_page,
        args=("home",)
    )


# =========================================================
# GUESS THE NUMBER — MINIGAME
# =========================================================

GTN_DIFFICULTIES = {
    "Very Easy": 10,
    "Easy": 50,
    "Normal": 100,
    "Hard": 500,
    "Extreme": 1000,
}

GTN_ICONS = {
    "Very Easy": "🟢",
    "Easy": "🔵",
    "Normal": "🟡",
    "Hard": "🟠",
    "Extreme": "🔴",
}


def start_guess_game(difficulty, total_guesses):

    max_number = GTN_DIFFICULTIES[difficulty]

    st.session_state.gtn_difficulty = difficulty
    st.session_state.gtn_total_guesses = total_guesses
    st.session_state.gtn_max_number = max_number
    st.session_state.gtn_secret = random.randint(1, max_number)
    st.session_state.gtn_history = []        # [(guess, "low"/"high"/"correct")]
    st.session_state.gtn_message = None
    st.session_state.gtn_celebrated = False
    st.session_state.gtn_stage = "play"

    st.session_state.pop("gtn_guess_input", None)


def back_to_guess_setup():

    st.session_state.gtn_stage = "setup"


def submit_guess():

    guess = int(st.session_state.gtn_guess_input)
    secret = st.session_state.gtn_secret
    history = st.session_state.gtn_history

    # Same number twice? Don't waste a guess on it.

    if any(past_guess == guess for past_guess, _ in history):

        st.session_state.gtn_message = {
            "kind": "warn",
            "text": f"⚠️ You already tried #{guess} — pick a different "
                    f"number. (No guess was used.)"
        }
        return

    if guess == secret:

        history.append((guess, "correct"))
        st.session_state.gtn_message = None
        st.session_state.gtn_stage = "won"
        return

    result = "low" if guess < secret else "high"
    history.append((guess, result))

    if len(history) >= st.session_state.gtn_total_guesses:

        st.session_state.gtn_message = None
        st.session_state.gtn_stage = "lost"
        return

    if result == "low":

        text = (
            f"📻 <b>Push push!</b> #{guess} was too LOW — "
            f"the number is <b>HIGHER</b>."
        )

    else:

        text = (
            f"📻 <b>Lift and coast!</b> #{guess} was too HIGH — "
            f"the number is <b>LOWER</b>."
        )

    st.session_state.gtn_message = {"kind": result, "text": text}


def lap_log_card(history):

    if not history:
        return

    rows = []

    for lap, (guess, result) in reversed(list(enumerate(history, start=1))):

        row_class = "lap-row"

        if result == "correct":
            label = "🏆 Correct!"
            row_class += " win"

        elif result == "low":
            label = "⬆️ Too low"

        else:
            label = "⬇️ Too high"

        rows.append(
            f'<div class="{row_class}">'
            f'<span>Lap {lap}</span>'
            f'<span>#{guess}</span>'
            f'<span>{label}</span>'
            f'</div>'
        )

    rows_html = "".join(rows)

    st.markdown(
        f"""
        <div class="f1-card">
            <div style="letter-spacing:2px; opacity:0.75;
                 text-transform:uppercase; font-size:12px;
                 color:#e10600; font-weight:800; margin-bottom:10px;">
                🕐 Lap Log
            </div>
            {rows_html}
        </div>
        """,
        unsafe_allow_html=True
    )


def guess_setup_page():

    st.title("🔢 Guess the Number")

    st.write(
        "Race control has locked a secret number in the garage. "
        "Find it before you run out of fuel (guesses)!"
    )

    names = list(GTN_DIFFICULTIES)

    with card("guess_setup"):

        section_label("🚦 Choose your difficulty")

        difficulty = st.radio(
            "Difficulty",
            names,
            index=names.index(st.session_state.gtn_difficulty),
            format_func=lambda n: (
                f"{GTN_ICONS[n]} {n}  ·  1 – {GTN_DIFFICULTIES[n]}"
            ),
            key="gtn_diff_choice",
            label_visibility="collapsed"
        )

        section_label("⛽ How many guesses?")

        total_guesses = st.slider(
            "Number of guesses",
            5,
            50,
            st.session_state.gtn_total_guesses,
            step=1,
            key="gtn_slider"
        )

        max_number = GTN_DIFFICULTIES[difficulty]

        # Guessing the middle of the remaining range every time wins within
        # this many guesses (the bit length of the range size).

        needed = max_number.bit_length()

        st.markdown(
            f"""
            <div class="chip-row" style="margin:6px 0 10px 0;">
                <div class="chip">{GTN_ICONS[difficulty]} {difficulty}</div>
                <div class="chip">🎯 Number: 1 – {max_number}</div>
                <div class="chip">⛽ {total_guesses} guesses</div>
            </div>
            """,
            unsafe_allow_html=True
        )

        if total_guesses >= needed:

            st.caption(
                f"💡 Pro tip: always guess the middle of what's left and "
                f"you'll win within {needed} guesses."
            )

        else:

            st.warning(
                f"Even a perfect strategy needs up to {needed} guesses "
                f"here — with only {total_guesses} you'll need some luck!"
            )

        st.button(
            "🏁 Start Race",
            use_container_width=True,
            on_click=start_guess_game,
            args=(difficulty, total_guesses)
        )


def guess_play_page():

    max_number = st.session_state.gtn_max_number
    total = st.session_state.gtn_total_guesses
    history = st.session_state.gtn_history
    difficulty = st.session_state.gtn_difficulty

    used = len(history)
    left = total - used

    # the window the secret number must still be in

    low, high = 1, max_number

    for guess, result in history:

        if result == "low":
            low = max(low, guess + 1)

        elif result == "high":
            high = min(high, guess - 1)

    st.title("🔢 Guess the Number")

    with card("guess_play"):

        st.markdown(
            f"""
            <div class="chip-row" style="margin-bottom:10px;">
                <div class="chip">{GTN_ICONS[difficulty]} {difficulty}</div>
                <div class="chip">🎯 Window: {low} – {high}</div>
            </div>
            """,
            unsafe_allow_html=True
        )

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric("Range", f"1 – {max_number}")

        with col2:
            st.metric("Guesses left", left)

        with col3:
            st.metric("Laps used", used)

        st.progress(left / total)

        message = st.session_state.gtn_message

        if message:

            css_class = "radio-hint warn" if message["kind"] == "warn" else "radio-hint"

            st.markdown(
                f'<div class="{css_class}">{message["text"]}</div>',
                unsafe_allow_html=True
            )

        st.number_input(
            f"Your guess (1 – {max_number})",
            min_value=1,
            max_value=max_number,
            value=max(1, max_number // 2),
            step=1,
            key="gtn_guess_input"
        )

        st.button(
            "🏎️ Send It!",
            use_container_width=True,
            on_click=submit_guess
        )

    lap_log_card(history)

    st.button(
        "🏳️ Retire from Race",
        use_container_width=True,
        on_click=back_to_guess_setup
    )


def guess_won_page():

    secret = st.session_state.gtn_secret
    max_number = st.session_state.gtn_max_number
    total = st.session_state.gtn_total_guesses
    history = st.session_state.gtn_history
    difficulty = st.session_state.gtn_difficulty

    used = len(history)
    best_possible = max_number.bit_length()

    if used == 1:

        title = "Pole to flag!"
        subtitle = (
            "First guess! Lights out and you nailed it straight away — "
            "pure Senna-level instinct."
        )

    elif used <= best_possible:

        title = "Fastest lap!"
        subtitle = (
            "Textbook strategy — you cracked it as quickly as a "
            "perfect race engineer would."
        )

    else:

        title = "Chequered flag!"
        subtitle = "You found it and brought the car home. Race won!"

    if not st.session_state.gtn_celebrated:

        st.balloons()
        st.session_state.gtn_celebrated = True

    st.title("🔢 Guess the Number")

    st.markdown(
        f"""
        <div class="victory-card">
            <div class="card-flag-strip"></div>
            <div style="font-size:56px;">🏆</div>
            <div class="result-title">{title}</div>
            <div class="driver-number">#{secret}</div>
            <div style="font-size:18px; font-weight:700; margin-bottom:6px;">
                🥇 P1 — Congratulations, champion! 🍾
            </div>
            <div style="opacity:0.85; margin-bottom:12px;">{subtitle}</div>
            <div class="chip-row" style="justify-content:center;">
                <div class="chip">{GTN_ICONS[difficulty]} {difficulty} (1 – {max_number})</div>
                <div class="chip">🏁 {used} of {total} guesses used</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    lap_log_card(history)

    st.button(
        "🔄 Race Again (same settings)",
        use_container_width=True,
        on_click=start_guess_game,
        args=(difficulty, total)
    )

    st.button(
        "⚙️ Change Difficulty",
        use_container_width=True,
        on_click=back_to_guess_setup
    )


def guess_lost_page():

    secret = st.session_state.gtn_secret
    max_number = st.session_state.gtn_max_number
    total = st.session_state.gtn_total_guesses
    history = st.session_state.gtn_history
    difficulty = st.session_state.gtn_difficulty

    st.title("🔢 Guess the Number")

    st.markdown(
        f"""
        <div class="dnf-card">
            <div class="card-flag-strip"></div>
            <div style="font-size:52px;">🔧</div>
            <div class="result-title">DNF — Out of fuel!</div>
            <div class="driver-number">#{secret}</div>
            <div style="font-size:16px; font-weight:700; margin-bottom:6px;">
                That was the secret number. Back to the garage!
            </div>
            <div style="opacity:0.85;">
                You used all {total} guesses on {difficulty}
                (1 – {max_number}). Shake it off — the next race is yours.
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    lap_log_card(history)

    st.button(
        "🔄 Try Again (same settings)",
        use_container_width=True,
        on_click=start_guess_game,
        args=(difficulty, total)
    )

    st.button(
        "⚙️ Change Difficulty",
        use_container_width=True,
        on_click=back_to_guess_setup
    )


def guess_page():

    stage = st.session_state.gtn_stage

    if stage == "play":
        guess_play_page()

    elif stage == "won":
        guess_won_page()

    elif stage == "lost":
        guess_lost_page()

    else:
        guess_setup_page()

    back_to_home_button()


# =========================================================
# TO DO LIST — "RACE TASKS"
# =========================================================

ss = st.session_state


def add_task():

    text = ss.get("todo_in", "").strip()

    if text:
        ss.todos.append({"id": ss.todo_next, "text": text, "done": False})
        ss.todo_next += 1

    ss.todo_in = ""


def toggle_task(task_id):

    for task in ss.todos:
        if task["id"] == task_id:
            task["done"] = not task["done"]


def delete_task(task_id):

    ss.todos = [t for t in ss.todos if t["id"] != task_id]


def todo_page():

    ss.setdefault("todos", [])
    ss.setdefault("todo_next", 1)

    st.title("✅ Race Tasks")

    with st.expander("➕ Add a task"):

        st.text_input(
            "What needs to be done?",
            key="todo_in",
            placeholder="e.g. Finish maths homework"
        )

        st.button(
            "🏁 Add task",
            key="todo_add",
            on_click=add_task,
            use_container_width=True
        )

    with card("todo"):

        section_label("🚦 Your tasks")

        if not ss.todos:
            st.caption("The grid is empty — add your first task above.")

        for task in ss.todos:

            c1, c2, c3 = st.columns([10, 1, 1], vertical_alignment="center")

            row_class = "todo-row done" if task["done"] else "todo-row"
            icon = "🏁" if task["done"] else "🔧"

            c1.markdown(
                f'<div class="{row_class}">'
                f'<span>{icon} {html.escape(task["text"])}</span></div>',
                unsafe_allow_html=True
            )

            c2.button(
                "↩️" if task["done"] else "✔️",
                key=f"mini_ok_{task['id']}",
                on_click=toggle_task,
                args=(task["id"],),
                help="Mark done / undo"
            )

            c3.button(
                "🗑️",
                key=f"mini_del_{task['id']}",
                on_click=delete_task,
                args=(task["id"],),
                help="Delete task"
            )

        total = len(ss.todos)
        done = sum(1 for t in ss.todos if t["done"])

        st.markdown('<div class="f1-flag-divider"></div>', unsafe_allow_html=True)

        st.progress(done / total if total else 0.0)

        st.markdown(f"**🏁 {done} out of {total} tasks done**")

        if total and done == total:
            st.success("🏆 Chequered flag — every task is done!")

    back_to_home_button()


# =========================================================
# STUDENT MONEY MANAGER — "PIT WALL"
# =========================================================

DATA_FILE = "student_money_data.csv"
CSV_COLUMNS = ["Date", "Type", "Category", "Description", "Amount (IDR)"]

# code: (symbol, IDR per 1 unit, number-input step, decimals)
# Rates are fixed approximations. Everything is stored in IDR.
CURRENCIES = {
    "IDR": ("Rp", 1, 5_000, 0),
    "USD": ("$", 16500, 1, 2),
    "EUR": ("€", 18000, 1, 2),
    "GBP": ("£", 21000, 1, 2),
    "JPY": ("¥", 110, 100, 0),
    "SGD": ("S$", 12500, 1, 2),
    "MYR": ("RM", 3700, 5, 2),
    "AUD": ("A$", 10800, 1, 2),
}

EXPENSE_CATEGORIES = {
    "Food": "🍔",
    "Transportation": "🚌",
    "School Supplies": "✏️",
    "Shopping": "🛍️",
    "Others": "📦",
}


def load_transactions():

    rows = []

    if os.path.exists(DATA_FILE):

        try:

            with open(DATA_FILE, newline="", encoding="utf-8-sig") as f:

                for i, r in enumerate(csv.DictReader(f), start=1):

                    rows.append({
                        "id": i,
                        "date": r["Date"],
                        "type": r["Type"],
                        "cat": r["Category"],
                        "desc": r["Description"],
                        "amt": float(r["Amount (IDR)"])
                    })

        except Exception:
            rows = []

    return rows


def init_money_state():

    if "mm_tx" not in ss:

        ss.mm_tx = load_transactions()
        ss.mm_next = max([t["id"] for t in ss.mm_tx], default=0) + 1
        ss.mm_cur = "IDR"
        ss.mm_open = False
        ss.mm_msg = None
        ss.mm_saved = [dict(t) for t in ss.mm_tx]
        ss.mm_saved_at = None


def money(idr):

    symbol, rate, _, decimals = CURRENCIES[ss.mm_cur]

    text = f"{idr / rate:,.{decimals}f}"

    if ss.mm_cur == "IDR":
        text = text.replace(",", ".")

    return f"{symbol} {text}"


def money_totals():

    allowance = sum(t["amt"] for t in ss.mm_tx if t["type"] == "Allowance")
    expenses = sum(t["amt"] for t in ss.mm_tx if t["type"] == "Expense")

    return allowance, expenses, allowance - expenses


def toggle_record_panel():

    ss.mm_open = not ss.mm_open
    ss.mm_msg = None


def save_transaction(kind):

    p = "a" if kind == "Allowance" else "e"
    cur = ss.mm_cur
    rate = CURRENCIES[cur][1]

    text = ss.get(f"mm_{p}_txt", "").strip()
    amount = ss.get(f"mm_{p}_amt_{cur}", 0.0) or 0.0
    when = ss.get(f"mm_{p}_date", date.today())

    category = (
        ss.get("mm_e_cat", "Others") if kind == "Expense" else "Allowance"
    )

    if not text or amount <= 0:

        ss.mm_msg = ("warn", "Fill everything in and enter an amount above 0.")
        return

    amount_idr = round(amount * rate, 2)

    ss.mm_tx.append({
        "id": ss.mm_next,
        "date": when.isoformat(),
        "type": kind,
        "cat": category,
        "desc": text,
        "amt": amount_idr
    })

    ss.mm_next += 1

    ss[f"mm_{p}_txt"] = ""
    ss[f"mm_{p}_amt_{cur}"] = 0.0

    ss.mm_msg = ("ok", f"{kind} saved: {text} — {money(amount_idr)}")


def delete_transaction():

    tx_id = ss.get("mm_del")

    ss.mm_tx = [t for t in ss.mm_tx if t["id"] != tx_id]

    ss.pop("mm_del", None)
    ss.mm_msg = None


def money_dashboard():

    allowance, expenses, balance = money_totals()

    fuel = max(0, min(100, balance / allowance * 100)) if allowance > 0 else 0
    negative = " neg" if balance < 0 else ""

    st.markdown(
        f"""
        <div class="mm-board">
            <div class="mm-tile in">
                <small>⛽ Total Allowance</small>
                <b>{money(allowance)}</b>
            </div>
            <div class="mm-tile out">
                <small>🔧 Total Expenses</small>
                <b>{money(expenses)}</b>
            </div>
            <div class="mm-tile bal{negative}">
                <small>🏁 Remaining Balance</small>
                <b>{money(balance)}</b>
            </div>
        </div>
        <div class="fuel"><div style="width:{fuel:.0f}%"></div></div>
        <div class="fuel-lbl">Fuel left: {fuel:.0f}%</div>
        """,
        unsafe_allow_html=True
    )


def record_panel():

    cur = ss.mm_cur
    symbol, _, step, decimals = CURRENCIES[cur]
    amount_format = f"%.{decimals}f"

    with card("record"):

        section_label("🧾 Record a transaction")

        mode = st.radio(
            "Type",
            ["Add Allowance", "Add Expense"],
            horizontal=True,
            key="mm_mode",
            label_visibility="collapsed"
        )

        if ss.mm_msg:

            show = st.success if ss.mm_msg[0] == "ok" else st.warning
            show(ss.mm_msg[1])

        if mode == "Add Allowance":

            st.text_input(
                "Where did the allowance come from?",
                key="mm_a_txt",
                placeholder="e.g. Mom, Dad, part-time job"
            )

            if ss.get("mm_a_txt", "").strip():

                st.number_input(
                    f"How much did you get? ({symbol})",
                    min_value=0.0,
                    step=float(step),
                    format=amount_format,
                    key=f"mm_a_amt_{cur}"
                )

                st.date_input(
                    "When did you get it?",
                    value=date.today(),
                    key="mm_a_date"
                )

                st.button(
                    "💾 Save allowance",
                    key="mm_save_a",
                    on_click=save_transaction,
                    args=("Allowance",),
                    use_container_width=True
                )

            else:

                st.caption("Type a source and press Enter to continue.")

        else:

            st.text_input(
                "What did you spend the money on?",
                key="mm_e_txt",
                placeholder="e.g. Lunch at the canteen"
            )

            if ss.get("mm_e_txt", "").strip():

                st.selectbox(
                    "Expense category",
                    list(EXPENSE_CATEGORIES),
                    key="mm_e_cat",
                    format_func=lambda c: f"{EXPENSE_CATEGORIES[c]} {c}"
                )

                st.number_input(
                    f"How much did you spend? ({symbol})",
                    min_value=0.0,
                    step=float(step),
                    format=amount_format,
                    key=f"mm_e_amt_{cur}"
                )

                st.date_input(
                    "When did you spend it?",
                    value=date.today(),
                    key="mm_e_date"
                )

                st.button(
                    "💾 Save expenses",
                    key="mm_save_e",
                    on_click=save_transaction,
                    args=("Expense",),
                    use_container_width=True
                )

            else:

                st.caption("Type what you bought and press Enter to continue.")


def history_card():

    with card("history"):

        section_label("🕐 Transaction History")

        if not ss.mm_tx:
            st.caption("No laps yet — record your first transaction.")
            return

        rows = []

        for t in sorted(ss.mm_tx, key=lambda t: (t["date"], t["id"]), reverse=True):

            income = t["type"] == "Allowance"

            icon = "⛽" if income else EXPENSE_CATEGORIES.get(t["cat"], "📦")
            sign = "+" if income else "−"

            rows.append(
                f'<div class="tx-row {"in" if income else "out"}">'
                f'<span>{icon} {html.escape(t["desc"])}'
                f'<small>{html.escape(t["cat"])} · {t["date"]}</small></span>'
                f'<span class="amt">{sign}{money(t["amt"])}</span>'
                f'</div>'
            )

        st.markdown("".join(rows), unsafe_allow_html=True)


def delete_card():

    with card("delete"):

        section_label("🗑️ Remove a wrong transaction")

        if not ss.mm_tx:
            st.caption("Nothing to remove yet.")
            return

        by_id = {t["id"]: t for t in ss.mm_tx}

        st.selectbox(
            "Pick the transaction",
            list(by_id),
            key="mm_del",
            format_func=lambda i: (
                f'{by_id[i]["date"]} · {by_id[i]["desc"]} · '
                f'{money(by_id[i]["amt"])}'
            )
        )

        st.button(
            "🗑️ Delete selected transaction",
            key="mm_del_btn",
            on_click=delete_transaction,
            use_container_width=True
        )


def csv_bytes(rows):

    # plain-CSV fallback (only used if the Excel export ever fails)

    buffer = io.StringIO()
    writer = csv.writer(buffer)

    writer.writerow(CSV_COLUMNS)

    for t in sorted(rows, key=lambda t: (t["date"], t["id"])):
        writer.writerow([t["date"], t["type"], t["cat"], t["desc"], t["amt"]])

    # utf-8-sig adds a BOM so Excel opens it correctly
    return buffer.getvalue().encode("utf-8-sig")


def excel_bytes(rows):
    """
    A real, neatly laid-out .xlsx workbook built with only the Python
    standard library (no openpyxl needed), so it works on any install.

    Sheet 1 "Pit Wall Data"  - every transaction, F1 styled, auto-fitted
    Sheet 2 "Race Summary"   - totals + spending per category
    """

    import zipfile
    from xml.sax.saxutils import escape

    RED, WHITE, BLACK = "E10600", "FFFFFF", "0B0B0B"
    DARK, DARKER, BORDER = "1A1A1A", "141414", "444444"
    GREEN, SALMON, GOLD, GREY = "7DFFA0", "FF7A6B", "FFD24A", "BBBBBB"

    # ---------- tiny style registry ----------

    fonts, fills, xfs = [], [None, "gray125"], []

    def reg(lst, item):
        if item not in lst:
            lst.append(item)
        return lst.index(item)

    reg(fonts, ("Arial", 10, False, False, WHITE))

    def style(color=WHITE, size=10, bold=False, italic=False, name="Arial",
              bg=None, border=False, fmt=0, h="left", indent=0):
        f = reg(fonts, (name, size, bold, italic, color))
        fl = reg(fills, bg) if bg else 0
        return reg(xfs, (f, fl, 1 if border else 0, fmt, h, indent))

    reg(xfs, (0, 0, 0, 0, "left", 0))          # default style 0

    DATEFMT, MONEYFMT, PCTFMT = 164, 4, 9      # 4 = #,##0.00 ; 9 = 0%

    # ---------- sheet model ----------

    def col_letter(n):
        s = ""
        while n:
            n, r = divmod(n - 1, 26)
            s = chr(65 + r) + s
        return s

    class Sheet:
        def __init__(self, name, tab):
            self.name, self.tab = name, tab
            self.cells, self.heights, self.widths = {}, {}, {}
            self.merges, self.freeze, self.filter = [], None, None

        def put(self, r, c, value, st, formula=None):
            self.cells[(r, c)] = (value, st, formula)

        def xml(self, selected):
            out = [
                '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
                '<worksheet xmlns="http://schemas.openxmlformats.org/'
                'spreadsheetml/2006/main">'
                f'<sheetPr><tabColor rgb="FF{self.tab}"/></sheetPr>'
                '<sheetViews><sheetView showGridLines="0" workbookViewId="0"'
                + (' tabSelected="1"' if selected else '') + '>'
            ]
            if self.freeze:
                out.append(
                    f'<pane ySplit="{self.freeze - 1}" '
                    f'topLeftCell="A{self.freeze}" activePane="bottomLeft" '
                    'state="frozen"/>'
                )
            out.append('</sheetView></sheetViews>'
                       '<sheetFormatPr defaultRowHeight="18"/><cols>')
            for c in sorted(self.widths):
                out.append(
                    f'<col min="{c}" max="{c}" width="{self.widths[c]}" '
                    'customWidth="1"/>'
                )
            out.append('</cols><sheetData>')

            for r in sorted({r for r, _ in self.cells} | set(self.heights)):
                ht = self.heights.get(r)
                out.append(
                    f'<row r="{r}"'
                    + (f' ht="{ht}" customHeight="1"' if ht else '') + '>'
                )
                for c in sorted(c for rr, c in self.cells if rr == r):
                    v, st, f = self.cells[(r, c)]
                    ref = f"{col_letter(c)}{r}"
                    if v is None and f is None:
                        out.append(f'<c r="{ref}" s="{st}"/>')
                    elif f is not None:
                        out.append(
                            f'<c r="{ref}" s="{st}"><f>{escape(f)}</f>'
                            f'<v>{v}</v></c>'
                        )
                    elif isinstance(v, (int, float)):
                        out.append(f'<c r="{ref}" s="{st}"><v>{v}</v></c>')
                    else:
                        text = "".join(
                            ch for ch in str(v) if ch >= " " or ch in "\t\n"
                        )
                        out.append(
                            f'<c r="{ref}" s="{st}" t="inlineStr"><is>'
                            f'<t xml:space="preserve">{escape(text)}</t>'
                            '</is></c>'
                        )
                out.append('</row>')

            out.append('</sheetData>')
            if self.filter:
                out.append(f'<autoFilter ref="{self.filter}"/>')
            if self.merges:
                out.append(f'<mergeCells count="{len(self.merges)}">')
                out += [f'<mergeCell ref="{m}"/>' for m in self.merges]
                out.append('</mergeCells>')
            out.append('</worksheet>')
            return "".join(out)

    def banner(sh, last_col, title, subtitle=None):
        """chequered strip + black title bar + red accent line (rows 1-4)"""
        sh.heights[1] = 10
        for c in range(1, last_col + 1):
            sh.put(1, c, None, style(bg=WHITE if c % 2 else BLACK))
        sh.put(2, 1, title, style(size=20, bold=True, bg=BLACK, indent=1))
        sh.heights[2] = 38
        sh.put(3, 1, subtitle or "",
               style(color=GREY, italic=True, bg=BLACK, indent=1))
        sh.heights[3] = 20
        for r in (2, 3):
            for c in range(2, last_col + 1):
                sh.put(r, c, None, style(bg=BLACK))
            sh.merges.append(f"A{r}:{col_letter(last_col)}{r}")
        sh.heights[4] = 5
        for c in range(1, last_col + 1):
            sh.put(4, c, None, style(bg=RED))

    # ---------- sheet 1: all transactions ----------

    ordered = sorted(rows, key=lambda t: (t["date"], t["id"]))

    ws = Sheet("Pit Wall Data", RED)

    banner(
        ws, 6, "F1 STUDENT HUB  ·  PIT WALL",
        f"Money report · generated {datetime.now():%d %b %Y, %H:%M} "
        "· all amounts in IDR"
    )

    headers = ["Lap", "Date", "Type", "Category", "Description", "Amount (IDR)"]
    aligns = ["center", "center", "center", "left", "left", "right"]

    for c, text in enumerate(headers, start=1):
        ws.put(5, c, text, style(size=11, bold=True, bg=RED, border=True,
                                 h=aligns[c - 1], indent=0 if c < 4 else 1))
    ws.heights[5] = 28

    first = 6

    for n, t in enumerate(ordered, start=1):

        r = first + n - 1
        income = t["type"] == "Allowance"
        band = DARK if n % 2 else DARKER
        accent = GREEN if income else SALMON

        try:
            serial = (date.fromisoformat(t["date"]) - date(1899, 12, 30)).days
        except Exception:
            serial = t["date"]

        base = dict(bg=band, border=True)

        ws.put(r, 1, n, style(**base, h="center"))
        ws.put(r, 2, serial,
               style(**base, h="center", fmt=DATEFMT if isinstance(serial, int) else 0))
        ws.put(r, 3, t["type"], style(**base, h="center", bold=True, color=accent))
        ws.put(r, 4, t["cat"], style(**base, indent=1))
        ws.put(r, 5, t["desc"], style(**base, indent=1))
        ws.put(r, 6, float(t["amt"]),
               style(**base, h="right", bold=True, color=accent,
                     name="Consolas", fmt=MONEYFMT, indent=1))
        ws.heights[r] = 22

    if not ordered:
        ws.put(first, 1, "No transactions yet — record your first lap!",
               style(color=GREY, italic=True, bg=DARK, indent=1))
        for c in range(2, 7):
            ws.put(first, c, None, style(bg=DARK))
        ws.merges.append("A6:F6")
        ws.heights[first] = 24

    last = first + max(len(ordered), 1) - 1

    # auto-fit the columns to what is actually in them
    longest = lambda k: max([len(str(t[k])) for t in ordered] + [0])
    ws.widths = {
        1: 7,
        2: 14,
        3: 14,
        4: max(16, min(28, longest("cat") + 6)),
        5: max(30, min(60, longest("desc") + 6)),
        6: 22,
    }

    ws.freeze = first
    if ordered:
        ws.filter = f"A5:F{last}"

    # ---------- sheet 2: summary ----------

    sm = Sheet("Race Summary", GOLD)

    allowance = sum(t["amt"] for t in ordered if t["type"] == "Allowance")
    expenses = sum(t["amt"] for t in ordered if t["type"] == "Expense")
    balance = allowance - expenses
    fuel = max(0, min(1, balance / allowance)) if allowance > 0 else 0

    banner(sm, 3, "RACE SUMMARY", "Totals for every transaction · IDR")

    types = f"'Pit Wall Data'!$C${first}:$C${last}"
    amts = f"'Pit Wall Data'!$F${first}:$F${last}"
    cats = f"'Pit Wall Data'!$D${first}:$D${last}"

    def line(r, label, value, formula, color, big=True, fmt=MONEYFMT):
        sm.put(r, 2, label, style(size=12 if big else 11, bold=True,
                                  bg=DARK, border=True, indent=1))
        sm.put(r, 3, value, style(size=13 if big else 11, bold=True, color=color,
                                  name="Consolas", bg=DARK, border=True,
                                  h="right", fmt=fmt, indent=1), formula)
        sm.heights[r] = 26 if big else 22

    line(6, "Total Allowance", allowance,
         f'SUMIF({types},"Allowance",{amts})', GREEN)
    line(7, "Total Expenses", expenses,
         f'SUMIF({types},"Expense",{amts})', SALMON)
    line(8, "Remaining Balance", balance, "C6-C7",
         GOLD if balance >= 0 else "FF3B1F")
    line(9, "Fuel left", fuel, "IF(C6>0,MAX(0,MIN(1,C8/C6)),0)",
         GOLD, big=False, fmt=PCTFMT)

    sm.put(11, 2, "Expense category",
           style(size=11, bold=True, bg=RED, border=True, indent=1))
    sm.put(11, 3, "Spent (IDR)",
           style(size=11, bold=True, bg=RED, border=True, h="right", indent=1))
    sm.heights[11] = 26

    r = 12
    for cat, icon in EXPENSE_CATEGORIES.items():
        spent = sum(t["amt"] for t in ordered
                    if t["type"] == "Expense" and t["cat"] == cat)
        line(r, f"{icon}  {cat}", spent,
             f'SUMIFS({amts},{types},"Expense",{cats},"{cat}")',
             SALMON, big=False)
        r += 1

    sm.widths = {1: 3, 2: 34, 3: 26}

    # ---------- package as .xlsx (a zip of XML files) ----------

    def font_xml(f):
        name, size, bold, italic, color = f
        return (
            "<font>" + ("<b/>" if bold else "") + ("<i/>" if italic else "")
            + f'<sz val="{size}"/><color rgb="FF{color}"/>'
            f'<name val="{name}"/></font>'
        )

    def fill_xml(f):
        if f is None:
            return '<fill><patternFill patternType="none"/></fill>'
        if f == "gray125":
            return '<fill><patternFill patternType="gray125"/></fill>'
        return (f'<fill><patternFill patternType="solid"><fgColor rgb="FF{f}"/>'
                '<bgColor indexed="64"/></patternFill></fill>')

    side = f'style="thin"><color rgb="FF{BORDER}"/>'
    border_none = "<border><left/><right/><top/><bottom/><diagonal/></border>"
    border_box = (
        f"<border><left {side}</left><right {side}</right>"
        f"<top {side}</top><bottom {side}</bottom><diagonal/></border>"
    )

    xf_xml = "".join(
        f'<xf numFmtId="{nf}" fontId="{fo}" fillId="{fi}" borderId="{bo}" '
        'applyNumberFormat="1" applyFont="1" applyFill="1" applyBorder="1" '
        'applyAlignment="1">'
        f'<alignment horizontal="{h}" vertical="center" indent="{ind}"/></xf>'
        for fo, fi, bo, nf, h, ind in xfs
    )

    styles = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<styleSheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main">'
        '<numFmts count="1"><numFmt numFmtId="164" formatCode="yyyy\\-mm\\-dd"/></numFmts>'
        f'<fonts count="{len(fonts)}">{"".join(font_xml(f) for f in fonts)}</fonts>'
        f'<fills count="{len(fills)}">{"".join(fill_xml(f) for f in fills)}</fills>'
        f'<borders count="2">{border_none}{border_box}</borders>'
        '<cellStyleXfs count="1"><xf numFmtId="0" fontId="0" fillId="0" borderId="0"/></cellStyleXfs>'
        f'<cellXfs count="{len(xfs)}">{xf_xml}</cellXfs>'
        '<cellStyles count="1"><cellStyle name="Normal" xfId="0" builtinId="0"/></cellStyles>'
        '</styleSheet>'
    )

    sheets = [ws, sm]

    workbook = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<workbook xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" '
        'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships">'
        '<bookViews><workbookView activeTab="0"/></bookViews><sheets>'
        + "".join(
            f'<sheet name="{s.name}" sheetId="{i}" r:id="rId{i}"/>'
            for i, s in enumerate(sheets, start=1)
        )
        + '</sheets><calcPr fullCalcOnLoad="1"/></workbook>'
    )

    wb_rels = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
        + "".join(
            f'<Relationship Id="rId{i}" Type="http://schemas.openxmlformats.org/'
            f'officeDocument/2006/relationships/worksheet" '
            f'Target="worksheets/sheet{i}.xml"/>'
            for i in range(1, len(sheets) + 1)
        )
        + f'<Relationship Id="rId{len(sheets) + 1}" Type="http://schemas.openxmlformats.org/'
        'officeDocument/2006/relationships/styles" Target="styles.xml"/>'
        '</Relationships>'
    )

    content_types = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
        '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
        '<Default Extension="xml" ContentType="application/xml"/>'
        '<Override PartName="/xl/workbook.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet.main+xml"/>'
        '<Override PartName="/xl/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.styles+xml"/>'
        + "".join(
            f'<Override PartName="/xl/worksheets/sheet{i}.xml" ContentType="application/'
            'vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/>'
            for i in range(1, len(sheets) + 1)
        )
        + '</Types>'
    )

    root_rels = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
        '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/'
        'relationships/officeDocument" Target="xl/workbook.xml"/></Relationships>'
    )

    out = io.BytesIO()

    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("[Content_Types].xml", content_types)
        z.writestr("_rels/.rels", root_rels)
        z.writestr("xl/workbook.xml", workbook)
        z.writestr("xl/_rels/workbook.xml.rels", wb_rels)
        z.writestr("xl/styles.xml", styles)
        for i, s in enumerate(sheets, start=1):
            z.writestr(f"xl/worksheets/sheet{i}.xml", s.xml(i == 1))

    return out.getvalue()


def export_file(rows):
    """Returns (bytes, file name, mime type) - .xlsx when possible."""

    stamp = datetime.now().strftime("%Y%m%d_%H%M")

    try:
        return (
            excel_bytes(rows),
            f"F1_Pit_Wall_Money_{stamp}.xlsx",
            "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        )
    except Exception:
        return csv_bytes(rows), f"F1_Pit_Wall_Money_{stamp}.csv", "text/csv"


_fragment = getattr(st, "fragment", None) or st.experimental_fragment


@_fragment(run_every=60)
def data_section():

    # auto-save at most once a minute (this fragment re-runs every 60 s)

    if ss.mm_saved_at is None or time.time() - ss.mm_saved_at >= 55:

        ss.mm_saved = [dict(t) for t in ss.mm_tx]
        ss.mm_saved_at = time.time()

        try:
            with open(DATA_FILE, "wb") as f:
                f.write(csv_bytes(ss.mm_saved))
        except Exception:
            pass

    with card("data"):

        section_label("📁 Your Data")

        stamp = datetime.fromtimestamp(ss.mm_saved_at).strftime("%H:%M:%S")

        st.caption(f"💾 Auto-saved every minute · last save {stamp}")

        if ss.mm_saved != ss.mm_tx:
            st.caption("⏳ New changes will be saved at the next auto-save.")

        if ss.mm_saved:

            st.dataframe(
                [
                    {
                        CSV_COLUMNS[0]: t["date"],
                        CSV_COLUMNS[1]: t["type"],
                        CSV_COLUMNS[2]: t["cat"],
                        CSV_COLUMNS[3]: t["desc"],
                        CSV_COLUMNS[4]: t["amt"],
                    }
                    for t in sorted(ss.mm_saved, key=lambda t: (t["date"], t["id"]))
                ],
                use_container_width=True,
                hide_index=True
            )

        else:

            st.caption("No saved data yet.")

        # always export the live data, not the last auto-save
        dl_data, dl_name, dl_mime = export_file(ss.mm_tx)

        st.download_button(
            "🏁 Download Excel (.xlsx)" if dl_name.endswith(".xlsx")
            else "🏁 Download (.csv)",
            data=dl_data,
            file_name=dl_name,
            mime=dl_mime,
            use_container_width=True,
            key="mm_dl"
        )


def money_page():

    init_money_state()

    st.title("💰 Student Money Manager")

    left, middle, right = st.columns([1, 9, 1])

    with left:

        with st.popover("💱"):

            codes = list(CURRENCIES)

            ss.mm_cur = st.selectbox(
                "Currency",
                codes,
                index=codes.index(ss.mm_cur),
                format_func=lambda c: f"{c} — {CURRENCIES[c][0]}"
            )

            if ss.mm_cur != "IDR":
                st.caption("Rates are approximate. Data is stored in IDR.")

    with right:

        st.button(
            "🧾",
            key="mini_rec",
            on_click=toggle_record_panel,
            help="Record a transaction"
        )

    with middle:

        with card("dash"):

            section_label("🏁 Money Dashboard")
            money_dashboard()

    if ss.mm_open:
        record_panel()

    history_card()
    delete_card()
    data_section()

    back_to_home_button()


# =========================================================
# PIT LANE ARCADE — REACTION LIGHTS
# =========================================================

REACTION_HTML = r"""
<div id="wrap">
<style>
    #wrap {
        font-family: Arial, Helvetica, sans-serif;
        background: #0a0a0a;
        border: 1px solid rgba(225,6,0,0.45);
        border-radius: 16px;
        padding: 18px 14px 16px;
        text-align: center;
        color: #fff;
        box-shadow: 0 0 18px rgba(225,6,0,0.15);
        user-select: none;
        -webkit-user-select: none;
        cursor: pointer;
    }
    .ttl {
        color: #e10600; font-weight: 800; letter-spacing: 2px;
        text-transform: uppercase; font-size: 14px;
    }
    #gantry {
        display: flex; justify-content: center; gap: 12px;
        margin: 18px auto 12px; padding: 14px 16px;
        background: #141414; border: 2px solid #2a2a2a;
        border-radius: 14px; width: fit-content; max-width: 100%;
        box-sizing: border-box;
    }
    .pod {
        background: #050505; border-radius: 10px; padding: 8px 7px;
        display: flex; flex-direction: column; gap: 8px;
        border: 1px solid #222;
    }
    .lamp {
        width: clamp(30px, 9vw, 56px); height: clamp(30px, 9vw, 56px);
        border-radius: 50%; background: #2b0000;
        box-shadow: inset 0 0 8px #000;
    }
    .pod.on .lamp {
        background: radial-gradient(circle at 35% 30%, #ff8a80, #e10600 55%, #8a0000);
        box-shadow: 0 0 22px 6px rgba(255,20,0,0.75);
    }
    #msg {
        font-size: 26px; font-weight: 900; letter-spacing: 1px;
        min-height: 34px; text-transform: uppercase;
    }
    #sub { opacity: 0.85; min-height: 40px; margin: 4px 8px 12px; font-size: 15px; }
    #go {
        display: block; width: 100%; max-width: 420px; margin: 0 auto;
        padding: 26px 10px; font-size: 22px; font-weight: 900;
        letter-spacing: 2px; text-transform: uppercase;
        background: linear-gradient(135deg, #ff2200, #b80500);
        border: 2px solid #ff5c48; border-radius: 14px;
        box-shadow: 0 4px 0 #6e0300, 0 10px 22px rgba(225,6,0,0.4);
        box-sizing: border-box;
    }
    #go.green {
        background: linear-gradient(135deg, #35d94a, #138a25);
        border-color: #9dffac; box-shadow: 0 4px 0 #0b5517, 0 10px 22px rgba(53,217,74,0.45);
    }
    .stats { display: flex; justify-content: center; gap: 10px; flex-wrap: wrap; margin-top: 16px; }
    .stat {
        background: rgba(225,6,0,0.12); border: 1px solid rgba(225,6,0,0.5);
        border-radius: 12px; padding: 8px 14px; min-width: 92px;
    }
    .stat b { display: block; font-size: 20px; }
    .stat span { font-size: 11px; opacity: 0.75; text-transform: uppercase; letter-spacing: 1px; }
    #log { margin-top: 12px; font-size: 13px; opacity: 0.8; min-height: 18px; }
</style>

<div class="ttl">🚦 Race Start Reaction</div>

<div id="gantry">
    <div class="pod"><div class="lamp"></div><div class="lamp"></div></div>
    <div class="pod"><div class="lamp"></div><div class="lamp"></div></div>
    <div class="pod"><div class="lamp"></div><div class="lamp"></div></div>
    <div class="pod"><div class="lamp"></div><div class="lamp"></div></div>
    <div class="pod"><div class="lamp"></div><div class="lamp"></div></div>
</div>

<div id="msg">Ready?</div>
<div id="sub">Five red lights come on, one by one. When they ALL go out — react as fast as you can!</div>

<div id="go">🏁 Start</div>

<div class="stats">
    <div class="stat"><b id="last">–</b><span>Last</span></div>
    <div class="stat"><b id="best">–</b><span>Best</span></div>
    <div class="stat"><b id="avg">–</b><span>Average</span></div>
</div>
<div id="log">Tip: click anywhere in this box, or press Space. F1 drivers typically react in about 0.2 s.</div>
</div>

<script>
(function () {
    const pods = Array.from(document.querySelectorAll('.pod'));
    const msg = document.getElementById('msg');
    const sub = document.getElementById('sub');
    const go = document.getElementById('go');
    const lastEl = document.getElementById('last');
    const bestEl = document.getElementById('best');
    const avgEl = document.getElementById('avg');
    const logEl = document.getElementById('log');

    let state = 'idle';          // idle | lights | hold | go | done
    let timers = [];
    let goTime = 0;
    let startedAt = 0;
    let times = [];
    let best = null;

    try {
        const saved = parseFloat(localStorage.getItem('f1_reaction_best'));
        if (!isNaN(saved)) { best = saved; bestEl.textContent = best + ' ms'; }
    } catch (e) {}

    function clearTimers() { timers.forEach(clearTimeout); timers = []; }

    function lights(n) {
        pods.forEach(function (p, i) { p.classList.toggle('on', i < n); });
    }

    function say(title, text, color) {
        msg.textContent = title;
        msg.style.color = color || '#fff';
        sub.textContent = text;
    }

    function rating(t) {
        if (t < 100) return '👀 Suspiciously quick — was that a lucky guess?';
        if (t < 200) return '🥇 Pole-position reflexes!';
        if (t < 250) return '🥈 Podium-worthy start!';
        if (t < 300) return '🥉 Solid launch — points finish.';
        if (t < 400) return '🛞 Midfield start — you lost a place or two.';
        return '🔧 Slow off the line — did the clutch bite late?';
    }

    function startSequence() {
        clearTimers();
        lights(0);
        state = 'lights';
        startedAt = performance.now();
        go.classList.remove('green');
        go.textContent = '🚦 Wait for it…';
        say('Lights…', 'Wait until ALL five lights go out, then hit it!');

        for (let i = 1; i <= 5; i++) {
            timers.push(setTimeout(function () {
                lights(i);
                if (i === 5) {
                    state = 'hold';
                    const delay = 400 + Math.random() * 2600;
                    timers.push(setTimeout(function () {
                        lights(0);
                        goTime = performance.now();
                        state = 'go';
                        go.classList.add('green');
                        go.textContent = '⚡ CLICK NOW!';
                        say('Lights out!', 'GO GO GO!', '#35d94a');
                    }, delay));
                }
            }, i * 800));
        }
    }

    function press() {
        if (state === 'idle' || state === 'done') {
            startSequence();
            return;
        }

        // ignore the tail end of the click that started the sequence
        if (performance.now() - startedAt < 300 && state === 'lights') return;

        if (state === 'lights' || state === 'hold') {
            clearTimers();
            lights(0);
            state = 'done';
            go.classList.remove('green');
            go.textContent = '🔄 Try again';
            say('Jump start!', '🚨 You moved before the lights went out — 5-second penalty!', '#ffd24a');
            logEl.textContent = 'False start. Patience wins races.';
            return;
        }

        if (state === 'go') {
            const t = Math.round(performance.now() - goTime);
            state = 'done';
            times.push(t);

            const avg = Math.round(times.reduce(function (a, b) { return a + b; }, 0) / times.length);
            const isBest = (best === null || t < best);

            if (isBest) {
                best = t;
                try { localStorage.setItem('f1_reaction_best', String(best)); } catch (e) {}
            }

            lastEl.textContent = t + ' ms';
            bestEl.textContent = best + ' ms';
            avgEl.textContent = avg + ' ms';

            go.classList.remove('green');
            go.textContent = '🔄 Race again';
            say(t + ' ms', rating(t) + (isBest ? '  ⭐ New personal best!' : ''), isBest ? '#ffd24a' : '#fff');
            logEl.textContent = 'This session: ' + times.slice(-5).join(' · ') + ' ms';
        }
    }

    document.getElementById('wrap').addEventListener('pointerdown', function (e) {
        e.preventDefault();
        press();
    });

    document.addEventListener('keydown', function (e) {
        if (e.code === 'Space' || e.code === 'Enter') {
            e.preventDefault();
            if (!e.repeat) press();
        }
    });
})();
</script>
"""


# =========================================================
# PIT LANE ARCADE — OVERTAKE CHALLENGE
# =========================================================

OVERTAKE_HTML = r"""
<div id="wrap">
<style>
    #wrap {
        font-family: Arial, Helvetica, sans-serif;
        background: #0a0a0a;
        border: 1px solid rgba(225,6,0,0.45);
        border-radius: 16px;
        padding: 14px;
        text-align: center;
        color: #fff;
        box-shadow: 0 0 18px rgba(225,6,0,0.15);
        user-select: none;
        -webkit-user-select: none;
    }
    .ttl { color: #e10600; font-weight: 800; letter-spacing: 2px; text-transform: uppercase; font-size: 14px; }
    .sub { opacity: 0.8; font-size: 12px; margin: 2px 0 10px; }
    canvas {
        width: 100%; max-width: 360px; height: auto;
        background: #000; border: 2px solid #e10600; border-radius: 10px;
        outline: none; cursor: pointer; touch-action: none;
    }
    .ctrl { display: flex; justify-content: center; gap: 10px; margin-top: 10px; }
    .ctrl button, #bS {
        font-weight: 800; color: #fff; cursor: pointer;
        background: linear-gradient(135deg, #ff2200, #b80500);
        border: 1px solid #ff5c48; border-radius: 10px;
        box-shadow: 0 3px 0 #6e0300; touch-action: manipulation;
    }
    .ctrl button { width: 92px; padding: 14px 0; font-size: 20px; }
    #bD { background: linear-gradient(135deg, #7b3df0, #4a1fb0); border-color: #b99bff; box-shadow: 0 3px 0 #2c1170; font-size: 16px !important; }
    #bS { margin-top: 12px; padding: 10px 22px; font-size: 14px; }
    .hint { color: #aaa; font-size: 11px; margin-top: 10px; line-height: 1.6; }
</style>

<div class="ttl">🏁 Overtake Challenge</div>
<div class="sub">Start P20 · pass all 19 cars · don't crash!</div>

<canvas id="ov" width="360" height="520" tabindex="0"></canvas>

<div class="ctrl">
    <button id="bL">◀</button>
    <button id="bD">DRS</button>
    <button id="bR">▶</button>
</div>

<div class="hint">
    Click the track to start, then:<br>
    ⬅️➡️ / A D change lane &nbsp;·&nbsp; ⬆️ / Space hold for DRS boost
</div>

<button id="bS">🔄 Restart</button>
</div>

<script>
(function () {
    const cv = document.getElementById('ov');
    const ctx = cv.getContext('2d');

    const W = 360, H = 520;
    const ROAD_X = 40, LANES = 4, LANE_W = 70;
    const CAR_H = 62, CAR_W = 34, PY = 410;
    const TOTAL = 19;            // cars to pass: P20 -> P1
    const AI_SPEED = 3;
    const TEAMS = ['#1e41ff', '#00d2be', '#ff8700', '#229971', '#2293d1',
                   '#b6babd', '#6692ff', '#52e252', '#f2f2f2', '#ff87bc'];

    const laneX = function (l) { return ROAD_X + LANE_W * l + LANE_W / 2; };

    let s;
    let drsHeld = false;
    let bestPos = null;
    let lastTs = 0;

    function fresh(mode) {
        return {
            mode: mode, lane: 1, x: laneX(1), cars: [], spawned: 0, passed: 0,
            acc: 120, boost: 100, scroll: 0, speed: 4.5, time: 0,
            flash: 0, flashText: '', crash: null
        };
    }

    s = fresh('idle');

    function startGame() {
        s = fresh('run');
        drsHeld = false;
        cv.focus();
    }

    function spawnRow() {
        const n = (Math.random() < 0.3 && s.spawned + 2 <= TOTAL) ? 2 : 1;
        const lanes = [0, 1, 2, 3].sort(function () { return Math.random() - 0.5; }).slice(0, n);

        lanes.forEach(function (l) {
            s.cars.push({
                lane: l, y: -CAR_H, passed: false,
                color: TEAMS[(Math.random() * TEAMS.length) | 0]
            });
            s.spawned++;
        });
    }

    function update(dt) {
        const drs = drsHeld && s.boost > 0;
        const base = 5.2 + Math.min(3, s.passed * 0.16);

        s.speed = base * (drs ? 1.35 : 1);
        s.boost = drs ? Math.max(0, s.boost - 0.9 * dt) : Math.min(100, s.boost + 0.35 * dt);
        s.scroll += s.speed * dt;
        s.time += dt * 16.67;
        s.x += (laneX(s.lane) - s.x) * Math.min(1, 0.22 * dt);

        const rel = (s.speed - AI_SPEED) * dt;
        s.acc += rel;

        const gap = Math.max(190, 270 - s.passed * 5);

        if (s.spawned < TOTAL && s.acc >= gap) {
            s.acc = 0;
            spawnRow();
        }

        for (let i = 0; i < s.cars.length; i++) {
            const c = s.cars[i];
            c.y += rel;

            if (!c.passed && c.y > PY + CAR_H) {
                c.passed = true;
                s.passed++;
                s.flash = 45;
                s.flashText = 'P' + (20 - s.passed);
            }

            if (!c.passed &&
                Math.abs(laneX(c.lane) - s.x) < CAR_W * 0.9 &&
                Math.abs(c.y - PY) < CAR_H * 0.9) {

                s.mode = 'over';
                s.crash = { x: s.x, y: PY };

                const pos = 20 - s.passed;
                if (bestPos === null || pos < bestPos) bestPos = pos;
                return;
            }
        }

        s.cars = s.cars.filter(function (c) { return c.y < H + 90; });

        if (s.flash > 0) s.flash -= dt;

        if (s.passed >= TOTAL) {
            s.mode = 'win';
            bestPos = 1;
        }
    }

    function drawCar(cx, cy, color, player) {
        ctx.save();
        ctx.translate(cx, cy);

        // tyres
        ctx.fillStyle = '#111';
        ctx.fillRect(-18, -22, 8, 17);
        ctx.fillRect(10, -22, 8, 17);
        ctx.fillRect(-18, 10, 8, 19);
        ctx.fillRect(10, 10, 8, 19);

        // wings
        ctx.fillStyle = color;
        ctx.fillRect(-17, -31, 34, 5);
        ctx.fillRect(-15, 28, 30, 5);

        // body
        ctx.beginPath();
        ctx.moveTo(-5, -30);
        ctx.lineTo(5, -30);
        ctx.lineTo(9, 0);
        ctx.lineTo(8, 28);
        ctx.lineTo(-8, 28);
        ctx.lineTo(-9, 0);
        ctx.closePath();
        ctx.fill();

        // cockpit / halo
        ctx.fillStyle = '#111';
        ctx.beginPath();
        ctx.ellipse(0, 3, 4, 7, 0, 0, Math.PI * 2);
        ctx.fill();

        if (player) {
            ctx.fillStyle = '#fff';
            ctx.fillRect(-1.5, -22, 3, 12);
        }

        ctx.restore();
    }

    function overlay(title, line1, line2, color) {
        ctx.fillStyle = 'rgba(0,0,0,0.72)';
        ctx.fillRect(20, 170, W - 40, 190);
        ctx.strokeStyle = color;
        ctx.lineWidth = 2;
        ctx.strokeRect(20, 170, W - 40, 190);

        ctx.textAlign = 'center';
        ctx.fillStyle = color;
        ctx.font = 'bold 24px Arial';
        ctx.fillText(title, W / 2, 218);

        ctx.fillStyle = '#fff';
        ctx.font = 'bold 15px Arial';
        ctx.fillText(line1, W / 2, 256);

        ctx.fillStyle = '#ccc';
        ctx.font = '13px Arial';
        ctx.fillText(line2, W / 2, 284);

        ctx.fillStyle = '#aaa';
        ctx.font = '12px Arial';
        ctx.fillText(bestPos === null ? 'Best finish: –' : 'Best finish: P' + bestPos, W / 2, 316);
        ctx.fillText('Click the track or press Space', W / 2, 340);
    }

    function draw() {
        // surroundings + road
        ctx.fillStyle = '#0d0d0d';
        ctx.fillRect(0, 0, W, H);
        ctx.fillStyle = '#2b2b2b';
        ctx.fillRect(ROAD_X, 0, LANE_W * LANES, H);

        // kerbs
        const off = s.scroll % 60;
        for (let i = -2; i * 30 < H + 60; i++) {
            const y = i * 30 + off;
            ctx.fillStyle = (i % 2 === 0) ? '#e10600' : '#f2f2f2';
            ctx.fillRect(ROAD_X - 10, y, 10, 30);
            ctx.fillRect(ROAD_X + LANE_W * LANES, y, 10, 30);
        }

        // lane dashes
        ctx.fillStyle = 'rgba(255,255,255,0.45)';
        for (let l = 1; l < LANES; l++) {
            for (let y = -60 + off; y < H; y += 60) {
                ctx.fillRect(ROAD_X + LANE_W * l - 2, y, 4, 30);
            }
        }

        // rivals
        s.cars.forEach(function (c) { drawCar(laneX(c.lane), c.y, c.color, false); });

        // player
        if (s.mode === 'over' && s.crash) {
            ctx.font = '48px serif';
            ctx.textAlign = 'center';
            ctx.fillText('💥', s.crash.x, s.crash.y + 16);
        } else {
            drawCar(s.x, PY, '#e10600', true);
        }

        // HUD
        ctx.fillStyle = 'rgba(0,0,0,0.65)';
        ctx.fillRect(0, 0, W, 46);

        ctx.textAlign = 'left';
        ctx.fillStyle = '#fff';
        ctx.font = 'bold 28px Arial';
        ctx.fillText('P' + (20 - s.passed), 12, 34);

        ctx.textAlign = 'center';
        ctx.fillStyle = '#ccc';
        ctx.font = 'bold 13px Arial';
        ctx.fillText(Math.round(s.speed * 40 + 100) + ' km/h', W / 2, 28);

        ctx.textAlign = 'right';
        ctx.fillStyle = '#b99bff';
        ctx.font = 'bold 11px Arial';
        ctx.fillText('DRS', W - 92, 28);

        ctx.fillStyle = '#333';
        ctx.fillRect(W - 84, 20, 74, 10);
        ctx.fillStyle = (drsHeld && s.boost > 0 && s.mode === 'run') ? '#35d94a' : '#7b3df0';
        ctx.fillRect(W - 84, 20, 74 * (s.boost / 100), 10);

        // "+1 position" popup
        if (s.flash > 0 && s.mode === 'run') {
            ctx.globalAlpha = Math.min(1, s.flash / 20);
            ctx.textAlign = 'center';
            ctx.fillStyle = '#35d94a';
            ctx.font = 'bold 30px Arial';
            ctx.fillText('Overtake! ' + s.flashText, W / 2, 100);
            ctx.globalAlpha = 1;
        }

        if (s.mode === 'idle') {
            overlay('LIGHTS OUT', 'Start P20 → climb to P1', 'Dodge the traffic, pass them all.', '#e10600');
        } else if (s.mode === 'over') {
            overlay('CRASH — DNF', 'Retired in P' + (20 - s.passed), 'Cars passed: ' + s.passed + ' of ' + TOTAL, '#ff5c48');
        } else if (s.mode === 'win') {
            overlay('P1 — RACE WIN! 🏆', 'Congratulations, champion!', 'All ' + TOTAL + ' cars passed in ' + (s.time / 1000).toFixed(1) + ' s', '#ffd24a');
        }
    }

    function loop(ts) {
        const dt = Math.min(3, (ts - lastTs) / 16.67 || 1);
        lastTs = ts;

        if (s.mode === 'run') update(dt);
        draw();

        requestAnimationFrame(loop);
    }

    function moveLane(d) {
        if (s.mode === 'run') s.lane = Math.max(0, Math.min(LANES - 1, s.lane + d));
    }

    document.addEventListener('keydown', function (e) {
        const k = e.code;

        if (['ArrowLeft', 'ArrowRight', 'ArrowUp', 'ArrowDown', 'Space'].indexOf(k) >= 0) {
            e.preventDefault();
        }

        if ((k === 'ArrowLeft' || k === 'KeyA') && !e.repeat) moveLane(-1);
        if ((k === 'ArrowRight' || k === 'KeyD') && !e.repeat) moveLane(1);

        if (k === 'ArrowUp' || k === 'KeyW' || k === 'Space') {
            if (s.mode !== 'run') { if (!e.repeat) startGame(); }
            else drsHeld = true;
        }

        if (k === 'Enter' && s.mode !== 'run' && !e.repeat) startGame();
    });

    document.addEventListener('keyup', function (e) {
        if (e.code === 'ArrowUp' || e.code === 'KeyW' || e.code === 'Space') drsHeld = false;
    });

    cv.addEventListener('pointerdown', function () {
        if (s.mode !== 'run') startGame();
        cv.focus();
    });

    document.getElementById('bL').addEventListener('pointerdown', function (e) {
        e.preventDefault();
        if (s.mode !== 'run') startGame(); else moveLane(-1);
    });

    document.getElementById('bR').addEventListener('pointerdown', function (e) {
        e.preventDefault();
        if (s.mode !== 'run') startGame(); else moveLane(1);
    });

    const bD = document.getElementById('bD');
    bD.addEventListener('pointerdown', function (e) { e.preventDefault(); drsHeld = true; });
    ['pointerup', 'pointerleave', 'pointercancel'].forEach(function (ev) {
        bD.addEventListener(ev, function () { drsHeld = false; });
    });

    document.getElementById('bS').addEventListener('click', startGame);

    requestAnimationFrame(loop);
})();
</script>
"""


# =========================================================
# PIT LANE ARCADE — PAGES + SIDEBAR MENU
# =========================================================

def tetris_page():

    st.title("🧱 Pit Stop Tetris")

    # same game as before, just with bigger blocks now that it has a page

    components.html(
        TETRIS_HTML.replace("this.cell = 16;", "this.cell = 26;"),
        height=740,
        scrolling=False
    )

    back_to_home_button()


def reaction_page():

    st.title("🚦 Reaction Lights")

    st.write(
        "Five lights. Lights out. Don't jump the start — and be quicker "
        "than the guy on the front row!"
    )

    components.html(REACTION_HTML, height=600, scrolling=False)

    back_to_home_button()


def overtake_page():

    st.title("🏁 Overtake Challenge")

    st.write(
        "You've qualified dead last. Weave through the field from P20 "
        "to P1 — one wrong move and it's a DNF."
    )

    components.html(OVERTAKE_HTML, height=830, scrolling=False)

    back_to_home_button()


ARCADE_GAMES = [
    ("🧱 Pit Stop Tetris", "tetris"),
    ("🚦 Reaction Lights", "reaction"),
    ("🏁 Overtake Challenge", "overtake"),
    ("🔢 Guess the Number", "guess"),
]


def open_arcade_game(page):

    if page == "guess":
        st.session_state.gtn_stage = "setup"

    st.session_state.page = page


def render_arcade_sidebar():

    with st.sidebar:

        st.markdown(
            '<div style="color:#e10600; font-weight:800; '
            'text-transform:uppercase; letter-spacing:1px; '
            'font-size:15px; margin-bottom:8px;">🎮 Pit Lane Arcade</div>',
            unsafe_allow_html=True
        )

        for label, page in ARCADE_GAMES:

            st.button(
                label,
                key=f"arcade_{page}",
                use_container_width=True,
                on_click=open_arcade_game,
                args=(page,)
            )


# =========================================================
# PAGE ROUTER
# =========================================================

# If the quiz data is missing (e.g. the session was reset), go home.

if (
    st.session_state.page in ("quiz", "quiz_results")
    and "quiz_questions" not in st.session_state
):
    st.session_state.page = "home"

PAGES = {
    "home": home_page,
    "profile": profile_page,
    "calculator": calculator_page,
    "grades": grades_page,
    "quiz_setup": quiz_setup_page,
    "quiz": quiz_page,
    "quiz_results": quiz_results_page,
    "guess": guess_page,
    "todo": todo_page,
    "money": money_page,
    "tetris": tetris_page,
    "reaction": reaction_page,
    "overtake": overtake_page,
}

render_arcade_sidebar()

PAGES.get(st.session_state.page, home_page)()
