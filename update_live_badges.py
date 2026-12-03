#!/usr/bin/env python3
"""Generate live animated background hero, bento focus cards, and telemetry SVGs for amar1026hub."""

from __future__ import annotations

import datetime as dt
import html
import json
import os
import re
import urllib.error
import urllib.request
from pathlib import Path

USERNAME = os.environ.get("GITHUB_USERNAME", "amar1026hub")
ROOT = Path(__file__).resolve().parent.parent
ASSETS_DIR = ROOT / "assets"
README_PATH = ROOT / "README.md"

LANG_COLORS = {
    "Python": "#3572A5",
    "C": "#64748b",
    "C++": "#f43f5e",
    "HTML": "#f97316",
    "CSS": "#8b5cf6",
    "JavaScript": "#eab308",
    "TypeScript": "#3b82f6",
    "Shell": "#22c55e",
    "Go": "#06b6d4",
    "Rust": "#fb923c",
    "PowerShell": "#38bdf8",
}


def github_get(url: str) -> dict | list:
    """Fetch JSON from GitHub REST API using optional GITHUB_TOKEN."""
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": f"{USERNAME}-readme-live-bot",
    }
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=15) as resp:
        return json.loads(resp.read().decode("utf-8"))


def fetch_profile_data() -> dict:
    """Collect live GitHub profile metrics and language distribution."""
    user = github_get(f"https://api.github.com/users/{USERNAME}")
    repos = github_get(
        f"https://api.github.com/users/{USERNAME}/repos?per_page=100&sort=updated"
    )

    own_repos = [r for r in repos if not r.get("fork")]
    total_stars = sum(r.get("stargazers_count", 0) for r in own_repos)
    total_forks = sum(r.get("forks_count", 0) for r in own_repos)

    lang_counts: dict[str, int] = {}
    for repo in own_repos:
        lang = repo.get("language")
        if lang:
            lang_counts[lang] = lang_counts.get(lang, 0) + max(repo.get("size", 1), 1)

    total_lang_weight = sum(lang_counts.values()) or 1
    top_langs = sorted(lang_counts.items(), key=lambda x: x[1], reverse=True)[:4]
    top_lang_pct = [
        (name, round(weight * 100 / total_lang_weight, 1), LANG_COLORS.get(name, "#34d399"))
        for name, weight in top_langs
    ]

    non_profile_repos = [r for r in own_repos if r.get("name") != USERNAME]
    latest_repo = non_profile_repos[0] if non_profile_repos else (own_repos[0] if own_repos else None)

    now_utc = dt.datetime.now(dt.timezone.utc)
    now_ist = now_utc + dt.timedelta(hours=5, minutes=30)

    return {
        "login": user.get("login", USERNAME),
        "name": user.get("name") or "Amarnath Bareth",
        "public_repos": user.get("public_repos", len(own_repos)),
        "followers": user.get("followers", 0),
        "following": user.get("following", 0),
        "total_stars": total_stars,
        "total_forks": total_forks,
        "top_langs": top_lang_pct,
        "latest_repo_name": latest_repo.get("name", "amar1026hub") if latest_repo else "amar1026hub",
        "latest_repo_lang": (latest_repo.get("language") or "Multi") if latest_repo else "Multi",
        "synced_ist": now_ist.strftime("%d %b %Y • %H:%M IST"),
    }


def render_hero_animated_svg(data: dict) -> str:
    """Render an executive dark-glass hero SVG with live animated aurora, grid pulses, particles, and radar."""
    roles = [
        "Cloud Security Engineer  •  IT Engineer",
        "Building Automation in Traffic Management",
        "SecOps  •  Linux (Amar(kali))  •  Systems Automation",
    ]
    role_nodes = []
    for idx, text in enumerate(roles):
        role_nodes.append(
            f'''    <text x="52" y="182" class="role r{idx}" style="animation-delay: {idx * 4}s">{html.escape(text)}</text>'''
        )

    particles = [
        (140, 260, 1.8, 0.0, 9),
        (230, 285, 1.4, 1.5, 11),
        (340, 270, 2.0, 3.0, 8),
        (460, 290, 1.5, 0.8, 10),
        (560, 275, 1.9, 2.2, 9),
        (650, 295, 1.3, 4.1, 12),
        (740, 265, 1.7, 1.1, 8.5),
        (860, 280, 2.1, 2.7, 10.5),
        (90, 290, 1.4, 3.5, 11.5),
        (410, 255, 1.6, 5.0, 9.5),
    ]
    particle_nodes = []
    for px, py, pr, pdelay, pdur in particles:
        particle_nodes.append(
            f'    <circle cx="{px}" cy="{py}" r="{pr}" fill="#38bdf8" class="particle" style="animation-duration: {pdur}s; animation-delay: -{pdelay}s"/>'
        )

    synced = html.escape(data["synced_ist"])
    repos = data["public_repos"]
    stars = data["total_stars"]
    followers = data["followers"]

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="960" height="320" viewBox="0 0 960 320" role="img" aria-label="Amarnath Bareth — Cloud Security Engineer Hero">
  <defs>
    <linearGradient id="bgBase" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#05080f"/>
      <stop offset="50%" stop-color="#0b1120"/>
      <stop offset="100%" stop-color="#07131d"/>
    </linearGradient>

    <radialGradient id="orbEmerald" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#10b981" stop-opacity="0.34"/>
      <stop offset="60%" stop-color="#10b981" stop-opacity="0.08"/>
      <stop offset="100%" stop-color="#10b981" stop-opacity="0"/>
    </radialGradient>

    <radialGradient id="orbCyan" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#0ea5e9" stop-opacity="0.36"/>
      <stop offset="60%" stop-color="#38bdf8" stop-opacity="0.09"/>
      <stop offset="100%" stop-color="#0ea5e9" stop-opacity="0"/>
    </radialGradient>

    <radialGradient id="orbIndigo" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#6366f1" stop-opacity="0.28"/>
      <stop offset="65%" stop-color="#6366f1" stop-opacity="0.05"/>
      <stop offset="100%" stop-color="#6366f1" stop-opacity="0"/>
    </radialGradient>

    <linearGradient id="borderGlow" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#34d399" stop-opacity="0.55"/>
      <stop offset="50%" stop-color="#38bdf8" stop-opacity="0.35"/>
      <stop offset="100%" stop-color="#6366f1" stop-opacity="0.45"/>
    </linearGradient>

    <linearGradient id="titleGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#f8fafc"/>
      <stop offset="70%" stop-color="#e2e8f0"/>
      <stop offset="100%" stop-color="#38bdf8"/>
    </linearGradient>

    <linearGradient id="waveGrad1" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#10b981" stop-opacity="0"/>
      <stop offset="50%" stop-color="#10b981" stop-opacity="0.45"/>
      <stop offset="100%" stop-color="#38bdf8" stop-opacity="0"/>
    </linearGradient>

    <linearGradient id="waveGrad2" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#38bdf8" stop-opacity="0"/>
      <stop offset="50%" stop-color="#38bdf8" stop-opacity="0.38"/>
      <stop offset="100%" stop-color="#6366f1" stop-opacity="0"/>
    </linearGradient>

    <pattern id="cyberGrid" width="36" height="36" patternUnits="userSpaceOnUse">
      <path d="M 36 0 L 0 0 0 36" fill="none" stroke="#1e293b" stroke-width="0.8" stroke-opacity="0.65"/>
    </pattern>

    <clipPath id="heroClip">
      <rect x="1" y="1" width="958" height="318" rx="18"/>
    </clipPath>
  </defs>

  <style>
    .orb1 {{ animation: drift1 14s ease-in-out infinite; }}
    .orb2 {{ animation: drift2 18s ease-in-out infinite; }}
    .orb3 {{ animation: drift3 16s ease-in-out infinite; }}
    .grid-pan {{ animation: gridDrift 20s linear infinite; }}
    .pulse-line {{
      stroke-dasharray: 120 840;
      animation: packet 6s linear infinite;
    }}
    .pulse-line-2 {{
      stroke-dasharray: 90 870;
      animation: packet 8s linear infinite reverse;
    }}
    .wave-flow {{
      animation: waveShift 10s ease-in-out infinite alternate;
    }}
    .particle {{
      animation: floatUp linear infinite;
    }}
    .ring-cw {{
      transform-origin: 785px 142px;
      animation: spinCW 28s linear infinite;
    }}
    .ring-ccw {{
      transform-origin: 785px 142px;
      animation: spinCCW 20s linear infinite;
    }}
    .shield-core {{
      animation: breathe 3.6s ease-in-out infinite;
    }}
    .live-dot {{
      animation: beacon 1.8s ease-in-out infinite;
    }}
    .role {{
      font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
      font-size: 16.5px;
      font-weight: 600;
      fill: #34d399;
      opacity: 0;
      animation: roleCycle 12s infinite;
    }}
    .name {{
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif;
      font-size: 44px;
      font-weight: 800;
      letter-spacing: -0.6px;
    }}
    .pill-txt {{
      font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
      font-size: 11px;
      font-weight: 700;
      fill: #a7f3d0;
      letter-spacing: 1.1px;
    }}
    .motto {{
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif;
      font-size: 14.5px;
      fill: #94a3b8;
    }}
    .foot-lbl {{
      font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
      font-size: 11.5px;
      fill: #cbd5e1;
    }}
    .foot-muted {{
      font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
      font-size: 11px;
      fill: #64748b;
    }}

    @keyframes drift1 {{
      0%, 100% {{ transform: translate(0px, 0px) scale(1); }}
      50% {{ transform: translate(75px, -30px) scale(1.12); }}
    }}
    @keyframes drift2 {{
      0%, 100% {{ transform: translate(0px, 0px) scale(1); }}
      50% {{ transform: translate(-80px, 35px) scale(1.08); }}
    }}
    @keyframes drift3 {{
      0%, 100% {{ transform: translate(0px, 0px); }}
      50% {{ transform: translate(45px, 40px); }}
    }}
    @keyframes gridDrift {{
      0% {{ transform: translate(0px, 0px); }}
      100% {{ transform: translate(36px, 36px); }}
    }}
    @keyframes packet {{
      0% {{ stroke-dashoffset: 960; }}
      100% {{ stroke-dashoffset: 0; }}
    }}
    @keyframes waveShift {{
      0% {{ transform: translateX(-30px); }}
      100% {{ transform: translateX(30px); }}
    }}
    @keyframes floatUp {{
      0% {{ transform: translateY(0px); opacity: 0; }}
      18% {{ opacity: 0.75; }}
      82% {{ opacity: 0.45; }}
      100% {{ transform: translateY(-250px); opacity: 0; }}
    }}
    @keyframes spinCW {{
      from {{ transform: rotate(0deg); }}
      to {{ transform: rotate(360deg); }}
    }}
    @keyframes spinCCW {{
      from {{ transform: rotate(360deg); }}
      to {{ transform: rotate(0deg); }}
    }}
    @keyframes breathe {{
      0%, 100% {{ opacity: 0.92; }}
      50% {{ opacity: 0.58; }}
    }}
    @keyframes beacon {{
      0%, 100% {{ opacity: 1; }}
      50% {{ opacity: 0.3; }}
    }}
    @keyframes roleCycle {{
      0%, 3% {{ opacity: 0; transform: translateY(5px); }}
      8%, 29% {{ opacity: 1; transform: translateY(0px); }}
      33%, 100% {{ opacity: 0; transform: translateY(-5px); }}
    }}
  </style>

  <!-- Clipped Live Background Layer -->
  <g clip-path="url(#heroClip)">
    <rect width="960" height="320" fill="url(#bgBase)"/>

    <!-- Animated Grid -->
    <g class="grid-pan">
      <rect x="-36" y="-36" width="1032" height="392" fill="url(#cyberGrid)"/>
    </g>

    <!-- Drifting Aurora Orbs -->
    <ellipse cx="190" cy="110" rx="280" ry="180" fill="url(#orbEmerald)" class="orb1"/>
    <ellipse cx="770" cy="150" rx="290" ry="190" fill="url(#orbCyan)" class="orb2"/>
    <ellipse cx="480" cy="240" rx="260" ry="150" fill="url(#orbIndigo)" class="orb3"/>

    <!-- Flowing Horizon Waves -->
    <g class="wave-flow">
      <path d="M -40 245 Q 200 190 480 235 T 1000 215" fill="none" stroke="url(#waveGrad1)" stroke-width="1.6"/>
      <path d="M -40 258 Q 250 285 520 232 T 1000 248" fill="none" stroke="url(#waveGrad2)" stroke-width="1.3"/>
    </g>

    <!-- Traveling Cyber Data Pulses -->
    <path d="M 0 68 L 560 68 L 605 112 L 960 112" fill="none" stroke="#1e293b" stroke-width="1"/>
    <path d="M 0 68 L 560 68 L 605 112 L 960 112" fill="none" stroke="#34d399" stroke-width="1.8" stroke-opacity="0.8" class="pulse-line"/>

    <path d="M 0 226 L 620 226 L 665 186 L 960 186" fill="none" stroke="#1e293b" stroke-width="1"/>
    <path d="M 0 226 L 620 226 L 665 186 L 960 186" fill="none" stroke="#38bdf8" stroke-width="1.6" stroke-opacity="0.75" class="pulse-line-2"/>

    <!-- Floating Ambient Particles -->
{chr(10).join(particle_nodes)}

    <!-- Animated Right-Side Security Radar & Cloud Shield -->
    <g>
      <circle cx="785" cy="142" r="94" fill="none" stroke="#38bdf8" stroke-opacity="0.14" stroke-width="1"/>
      <circle cx="785" cy="142" r="80" fill="none" stroke="#34d399" stroke-opacity="0.32" stroke-width="1.2" stroke-dasharray="10 8 3 8" class="ring-cw"/>
      <circle cx="785" cy="142" r="62" fill="none" stroke="#38bdf8" stroke-opacity="0.38" stroke-width="1.2" stroke-dasharray="18 10" class="ring-ccw"/>
      <circle cx="785" cy="142" r="46" fill="#0b1322" fill-opacity="0.75" stroke="#1e293b" stroke-width="1.2"/>

      <!-- Minimal Shield + Terminal Emblem -->
      <g class="shield-core">
        <path d="M785 107 L812 118 V142 C812 160 799 173 785 179 C771 173 758 160 758 142 V118 Z"
              fill="#0f172a" stroke="#34d399" stroke-width="1.8"/>
        <path d="M773 135 L781 142 L773 149" fill="none" stroke="#38bdf8" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>
        <line x1="785" y1="149" x2="797" y2="149" stroke="#34d399" stroke-width="2.4" stroke-linecap="round"/>
      </g>
    </g>

    <!-- Bottom Frosted Telemetry Strip -->
    <rect x="0" y="268" width="960" height="52" fill="#05080f" fill-opacity="0.78"/>
    <line x1="0" y1="268" x2="960" y2="268" stroke="#1e293b" stroke-width="1"/>
  </g>

  <!-- Outer Glass Border -->
  <rect x="1" y="1" width="958" height="318" rx="18" fill="none" stroke="url(#borderGlow)" stroke-width="1.4"/>

  <!-- Left Executive Content -->
  <g>
    <!-- Live Status Pill -->
    <rect x="52" y="42" width="298" height="28" rx="14" fill="#064e3b" fill-opacity="0.45" stroke="#10b981" stroke-opacity="0.55" stroke-width="1"/>
    <circle cx="70" cy="56" r="4" fill="#34d399" class="live-dot"/>
    <text x="83" y="60" class="pill-txt">LIVE // CLOUD SECURITY &amp; IT OPS</text>

    <!-- Main Name -->
    <text x="52" y="136" class="name" fill="url(#titleGrad)">Amarnath Bareth</text>

    <!-- Animated Role Line -->
{chr(10).join(role_nodes)}

    <!-- Tagline -->
    <text x="52" y="220" class="motto">Securing cloud infrastructure, hardening Linux systems, and automating real-world workflows.</text>
  </g>

  <!-- Bottom Live Telemetry Text -->
  <circle cx="58" cy="294" r="3.5" fill="#34d399" class="live-dot"/>
  <text x="70" y="298" class="foot-lbl">@amar1026hub  •  Alias: Amar(kali)  •  India</text>

  <text x="515" y="298" class="foot-lbl">{repos} Public Repos   |   {stars} Stars   |   {followers} Followers</text>
  <text x="914" y="298" text-anchor="end" class="foot-muted">Synced {synced}</text>
</svg>
'''


def render_bento_focus_svg(data: dict) -> str:
    """Render a sleek 2-card glassmorphic Bento SVG for Current Mission and Operator Profile."""
    latest_repo = html.escape(data["latest_repo_name"][:28])
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="960" height="164" viewBox="0 0 960 164" role="img" aria-label="Current Focus and Operator Overview">
  <defs>
    <linearGradient id="cardBg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#0b1120"/>
      <stop offset="100%" stop-color="#090e1a"/>
    </linearGradient>
  </defs>
  <style>
    .tag {{
      font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
      font-size: 11px;
      font-weight: 700;
      letter-spacing: 1.1px;
    }}
    .card-title {{
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif;
      font-size: 18px;
      font-weight: 700;
      fill: #f8fafc;
    }}
    .body {{
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif;
      font-size: 13.5px;
      fill: #94a3b8;
    }}
    .mono {{
      font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
      font-size: 12px;
      fill: #cbd5e1;
    }}
    .pulse {{ animation: p 2s ease-in-out infinite; }}
    @keyframes p {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.35; }} }}
  </style>

  <!-- Left Bento Card: Active Build -->
  <rect x="1" y="1" width="468" height="162" rx="14" fill="url(#cardBg)" stroke="#1e293b" stroke-width="1.3"/>
  <rect x="1" y="1" width="468" height="3" rx="1.5" fill="#10b981" fill-opacity="0.75"/>
  <circle cx="26" cy="30" r="4" fill="#34d399" class="pulse"/>
  <text x="38" y="34" class="tag" fill="#34d399">ACTIVE MISSION</text>
  <text x="24" y="68" class="card-title">Automation in Traffic Management</text>
  <text x="24" y="94" class="body">Designing intelligent automation &amp; control systems</text>
  <text x="24" y="114" class="body">to streamline real-world urban traffic operations.</text>
  <rect x="24" y="130" width="230" height="20" rx="6" fill="#0f172a" stroke="#1e293b"/>
  <text x="34" y="144" class="mono">Latest repo: {latest_repo}</text>

  <!-- Right Bento Card: Operator Dossier -->
  <rect x="491" y="1" width="468" height="162" rx="14" fill="url(#cardBg)" stroke="#1e293b" stroke-width="1.3"/>
  <rect x="491" y="1" width="468" height="3" rx="1.5" fill="#38bdf8" fill-opacity="0.75"/>
  <circle cx="516" cy="30" r="4" fill="#38bdf8"/>
  <text x="528" y="34" class="tag" fill="#38bdf8">OPERATOR DOSSIER</text>
  <text x="514" y="68" class="card-title">Cloud Security &amp; IT Engineering</text>
  <text x="514" y="94" class="body">Ask me about: Cloud Security, Tech Support &amp; Collabs</text>
  <text x="514" y="114" class="body">Motto: "I Love Problems and Problems Love Me"</text>
  <rect x="514" y="130" width="248" height="20" rx="6" fill="#0f172a" stroke="#1e293b"/>
  <text x="524" y="144" class="mono">Reach out: abareth358@gmail.com</text>
</svg>
'''


def render_telemetry_hud_svg(data: dict) -> str:
    """Render a cohesive glassmorphic Language & Activity Telemetry SVG."""
    langs = data["top_langs"] or [("Python", 50.0, "#3572A5"), ("C++", 30.0, "#f43f5e"), ("C", 20.0, "#64748b")]

    bar_x = 32
    bar_w = 896
    cursor = bar_x
    segments = []
    legend = []
    for idx, (lang, pct, color) in enumerate(langs):
        seg_w = max(12.0, (pct / 100.0) * bar_w)
        if idx == len(langs) - 1:
            seg_w = max(12.0, (bar_x + bar_w) - cursor)
        segments.append(
            f'    <rect x="{cursor:.1f}" y="68" width="{seg_w:.1f}" height="10" rx="3" fill="{color}"/>'
        )
        cursor += seg_w

        lx = 32 + idx * 225
        legend.append(
            f'''    <circle cx="{lx + 5}" cy="104" r="4.5" fill="{color}"/>
    <text x="{lx + 16}" y="108" class="mono">{html.escape(lang)} — {pct}%</text>'''
        )

    synced = html.escape(data["synced_ist"])

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="960" height="136" viewBox="0 0 960 136" role="img" aria-label="Live Codebase Language Telemetry">
  <defs>
    <linearGradient id="hudBg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#0b1120"/>
      <stop offset="100%" stop-color="#090e1a"/>
    </linearGradient>
    <linearGradient id="sweepGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#38bdf8" stop-opacity="0"/>
      <stop offset="50%" stop-color="#34d399" stop-opacity="0.45"/>
      <stop offset="100%" stop-color="#38bdf8" stop-opacity="0"/>
    </linearGradient>
    <clipPath id="hudClip">
      <rect x="1" y="1" width="958" height="134" rx="14"/>
    </clipPath>
  </defs>
  <style>
    .hdr {{
      font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
      font-size: 12px;
      font-weight: 700;
      fill: #38bdf8;
      letter-spacing: 1px;
    }}
    .sub {{
      font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
      font-size: 11px;
      fill: #64748b;
    }}
    .mono {{
      font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
      font-size: 12.5px;
      fill: #cbd5e1;
    }}
    .scan {{ animation: sweep 5.5s linear infinite; }}
    @keyframes sweep {{
      0% {{ transform: translateX(-260px); }}
      100% {{ transform: translateX(980px); }}
    }}
  </style>

  <rect x="1" y="1" width="958" height="134" rx="14" fill="url(#hudBg)" stroke="#1e293b" stroke-width="1.3"/>
  <g clip-path="url(#hudClip)">
    <rect x="0" y="1" width="240" height="2.5" fill="url(#sweepGrad)" class="scan"/>
  </g>

  <text x="32" y="34" class="hdr">CODEBASE LANGUAGE TELEMETRY</text>
  <text x="928" y="34" text-anchor="end" class="sub">Auto-synced {synced}</text>
  <text x="32" y="54" class="sub">Live distribution across public non-fork repositories on @{html.escape(data['login'])}</text>

  <rect x="32" y="68" width="896" height="10" rx="4" fill="#1e293b"/>
{chr(10).join(segments)}
{chr(10).join(legend)}
</svg>
'''


def update_readme_sync_stamp(data: dict) -> None:
    """Update the live sync comment block in README.md if present."""
    if not README_PATH.exists():
        return
    content = README_PATH.read_text(encoding="utf-8")
    pattern = re.compile(
        r"<!-- LIVE_SYNC:START -->.*?<!-- LIVE_SYNC:END -->",
        re.DOTALL,
    )
    replacement = (
        "<!-- LIVE_SYNC:START -->\n"
        f"<sub>⚡ Auto-synced via GitHub Actions on **{data['synced_ist']}** "
        f"• **{data['public_repos']}** public repos • **{data['total_stars']}** stars • "
        f"**{data['followers']}** followers</sub>\n"
        "<!-- LIVE_SYNC:END -->"
    )
    updated, count = pattern.subn(replacement, content)
    if count > 0 and updated != content:
        README_PATH.write_text(updated, encoding="utf-8")


def main() -> None:
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    try:
        data = fetch_profile_data()
    except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as exc:
        print(f"Warning: GitHub API fetch failed ({exc}); using fallback profile data.")
        now_ist = dt.datetime.now(dt.timezone.utc) + dt.timedelta(hours=5, minutes=30)
        data = {
            "login": USERNAME,
            "name": "Amarnath Bareth",
            "public_repos": 3,
            "followers": 0,
            "following": 0,
            "total_stars": 0,
            "total_forks": 0,
            "top_langs": [("HTML", 45.0, "#f97316"), ("CSS", 30.0, "#8b5cf6"), ("Python", 25.0, "#3572A5")],
            "latest_repo_name": "Urban-Air-Quality-Assistant",
            "latest_repo_lang": "HTML",
            "synced_ist": now_ist.strftime("%d %b %Y • %H:%M IST"),
        }

    (ASSETS_DIR / "hero-animated.svg").write_text(render_hero_animated_svg(data), encoding="utf-8")
    (ASSETS_DIR / "bento-focus.svg").write_text(render_bento_focus_svg(data), encoding="utf-8")
    (ASSETS_DIR / "cyber-telemetry.svg").write_text(render_telemetry_hud_svg(data), encoding="utf-8")
    update_readme_sync_stamp(data)
    print(f"Updated live animated SVGs in {ASSETS_DIR} for @{USERNAME} ({data['synced_ist']}).")


if __name__ == "__main__":
    main()
