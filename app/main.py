from fastapi import FastAPI, status
from fastapi.responses import HTMLResponse
from prometheus_fastapi_instrumentator import Instrumentator
import time

app = FastAPI(
    title="DevPulse Cloud Health Monitor",
    description="DevOps Microservice with Cloud-Native Monitoring & GitOps",
    version="2.0.0"
)

# Prometheus metrics setup (automatically exposes /metrics)
Instrumentator().instrument(app).expose(app)

DASHBOARD_HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>DEVPULSE — Cloud Architecture</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Cinzel:wght@500;600;700&family=Montserrat:wght@200;300;400;500;600&family=JetBrains+Mono:wght@300;400;500&display=swap" rel="stylesheet">
  <style>
    * { margin: 0; padding: 0; box-sizing: border-box; }
    :root {
      --bg: #000000;
      --surface: #070709;
      --gold: #d4af37;
      --gold-light: #f3e5ab;
      --gold-dim: rgba(212, 175, 55, 0.25);
      --gold-glow: rgba(212, 175, 55, 0.45);
      --text: #ffffff;
      --muted: #8a8d96;
      --border: rgba(255, 255, 255, 0.08);
      --emerald: #10b981;
    }

    html { scroll-behavior: smooth; }

    body {
      background-color: var(--bg);
      color: var(--text);
      font-family: 'Montserrat', sans-serif;
      min-height: 100vh;
      overflow-x: hidden;
      background-image:
        radial-gradient(circle at 50% 45%, rgba(212, 175, 55, 0.07) 0%, transparent 55%),
        radial-gradient(circle at 50% 0%, rgba(255, 255, 255, 0.03) 0%, transparent 40%);
    }

    /* Subtle animated luxury grain/grid */
    .ambient-grid {
      position: fixed;
      inset: 0;
      background-image: 
        linear-gradient(rgba(212, 175, 55, 0.03) 1px, transparent 1px),
        linear-gradient(90deg, rgba(212, 175, 55, 0.03) 1px, transparent 1px);
      background-size: 64px 64px;
      mask-image: radial-gradient(circle at center, black 30%, transparent 80%);
      pointer-events: none;
      z-index: 0;
    }

    /* Top Luxury Navbar (Bruno Milano Inspired) */
    .navbar {
      position: relative;
      z-index: 10;
      width: 100%;
      max-width: 1320px;
      margin: 0 auto;
      padding: 26px 40px 18px;
      border-bottom: 1px solid var(--border);
    }

    .nav-top {
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-bottom: 22px;
    }

    .nav-icon-btn {
      width: 36px;
      height: 36px;
      display: flex;
      align-items: center;
      justify-content: center;
      color: var(--muted);
      transition: color 0.3s ease;
      text-decoration: none;
    }
    .nav-icon-btn:hover { color: var(--gold); }

    .brand-center {
      display: flex;
      flex-direction: column;
      align-items: center;
      gap: 6px;
    }

    .brand-crest {
      width: 34px;
      height: 34px;
      display: flex;
      align-items: center;
      justify-content: center;
    }

    .brand-name {
      font-family: 'Cinzel', serif;
      font-size: 19px;
      letter-spacing: 0.32em;
      color: var(--gold);
      font-weight: 600;
      text-indent: 0.32em;
    }

    .nav-right-group {
      display: flex;
      align-items: center;
      gap: 18px;
    }

    .live-pill {
      display: inline-flex;
      align-items: center;
      gap: 8px;
      font-family: 'JetBrains Mono', monospace;
      font-size: 10px;
      letter-spacing: 0.18em;
      color: var(--gold-light);
      padding: 6px 14px;
      border: 1px solid var(--gold-dim);
      border-radius: 999px;
      background: rgba(212, 175, 55, 0.04);
    }

    .live-dot {
      width: 6px;
      height: 6px;
      border-radius: 50%;
      background: var(--emerald);
      box-shadow: 0 0 10px var(--emerald);
      animation: pulseDot 2s infinite;
    }

    @keyframes pulseDot {
      0%, 100% { opacity: 1; transform: scale(1); }
      50% { opacity: 0.35; transform: scale(0.75); }
    }

    .nav-links {
      display: flex;
      justify-content: center;
      gap: 34px;
      flex-wrap: wrap;
    }

    .nav-links a {
      color: #d1d5db;
      text-decoration: none;
      font-size: 12px;
      font-weight: 400;
      letter-spacing: 0.14em;
      text-transform: uppercase;
      position: relative;
      padding-bottom: 6px;
      transition: color 0.3s ease;
    }

    .nav-links a::after {
      content: '';
      position: absolute;
      bottom: 0;
      left: 0;
      width: 0%;
      height: 1px;
      background: var(--gold);
      transition: width 0.35s cubic-bezier(0.25, 1, 0.5, 1);
    }

    .nav-links a:hover, .nav-links a.active {
      color: var(--gold-light);
    }

    .nav-links a:hover::after, .nav-links a.active::after {
      width: 100%;
    }

    /* Hero Editorial Section (Left Spec / Center 3D Exploded Stack / Right CTA) */
    .hero-stage {
      position: relative;
      z-index: 5;
      max-width: 1320px;
      margin: 0 auto;
      padding: 50px 40px 60px;
      display: grid;
      grid-template-columns: 1fr 1.5fr 1fr;
      align-items: center;
      gap: 20px;
      min-height: 540px;
    }

    .editorial-left, .editorial-right {
      display: flex;
      flex-direction: column;
      gap: 18px;
    }

    .editorial-right {
      align-items: flex-end;
      text-align: right;
    }

    .editorial-kicker {
      font-size: 12px;
      font-weight: 300;
      letter-spacing: 0.38em;
      line-height: 2;
      color: #e5e7eb;
      text-transform: uppercase;
    }

    .editorial-sub {
      font-family: 'JetBrains Mono', monospace;
      font-size: 11px;
      color: var(--muted);
      letter-spacing: 0.08em;
      line-height: 1.7;
      max-width: 260px;
    }

    .gold-cta-btn {
      display: inline-flex;
      align-items: center;
      justify-content: center;
      gap: 12px;
      padding: 15px 34px;
      border: 1px solid var(--gold-dim);
      border-radius: 999px;
      color: var(--gold-light);
      text-decoration: none;
      font-size: 11px;
      font-weight: 500;
      letter-spacing: 0.25em;
      text-transform: uppercase;
      background: rgba(212, 175, 55, 0.03);
      position: relative;
      overflow: hidden;
      transition: all 0.4s cubic-bezier(0.25, 1, 0.5, 1);
      cursor: pointer;
    }

    .gold-cta-btn::before {
      content: '';
      position: absolute;
      top: 0;
      left: -100%;
      width: 60%;
      height: 100%;
      background: linear-gradient(90deg, transparent, rgba(212, 175, 55, 0.28), transparent);
      transition: left 0.6s ease;
    }

    .gold-cta-btn:hover::before {
      left: 140%;
    }

    .gold-cta-btn:hover {
      border-color: var(--gold);
      background: rgba(212, 175, 55, 0.1);
      box-shadow: 0 0 30px rgba(212, 175, 55, 0.25);
      transform: translateY(-2px);
    }

    /* 3D Exploded Architecture Stack (Like Bruno Milano Exploded Watch) */
    .stack-viewport {
      perspective: 1200px;
      display: flex;
      justify-content: center;
      align-items: center;
      height: 440px;
      position: relative;
    }

    /* Vertical golden axis beam */
    .axis-beam {
      position: absolute;
      width: 1px;
      height: 360px;
      background: linear-gradient(180deg, transparent, var(--gold-dim), var(--gold), var(--gold-dim), transparent);
      z-index: 1;
      opacity: 0.6;
    }

    .stack-3d {
      position: relative;
      width: 280px;
      height: 360px;
      transform-style: preserve-3d;
      transition: transform 0.2s ease-out;
      z-index: 2;
    }

    .layer-card {
      position: absolute;
      left: 50%;
      width: 240px;
      height: 140px;
      margin-left: -120px;
      border-radius: 16px;
      background: linear-gradient(135deg, rgba(22, 22, 26, 0.92), rgba(8, 8, 10, 0.96));
      border: 1px solid rgba(212, 175, 55, 0.35);
      box-shadow:
        0 20px 45px rgba(0, 0, 0, 0.85),
        inset 0 1px 1px rgba(255, 255, 255, 0.12),
        0 0 22px rgba(212, 175, 55, 0.08);
      transform: rotateX(58deg) rotateZ(-32deg);
      transform-style: preserve-3d;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      padding: 16px 18px;
      transition: all 0.45s cubic-bezier(0.25, 1, 0.5, 1);
      cursor: pointer;
    }

    .layer-card:hover {
      border-color: var(--gold);
      box-shadow:
        0 28px 55px rgba(0, 0, 0, 0.95),
        0 0 35px rgba(212, 175, 55, 0.35);
    }

    /* Exploded Z-axis spacing & continuous GIF-like levitation */
    .layer-1 { top: 10px;  animation: float1 4.5s ease-in-out infinite; z-index: 4; }
    .layer-2 { top: 92px;  animation: float2 4.5s ease-in-out infinite; z-index: 3; }
    .layer-3 { top: 174px; animation: float3 4.5s ease-in-out infinite; z-index: 2; }
    .layer-4 { top: 256px; animation: float4 4.5s ease-in-out infinite; z-index: 1; }

    @keyframes float1 {
      0%, 100% { transform: rotateX(58deg) rotateZ(-32deg) translateZ(0px); }
      50% { transform: rotateX(58deg) rotateZ(-32deg) translateZ(14px); }
    }
    @keyframes float2 {
      0%, 100% { transform: rotateX(58deg) rotateZ(-32deg) translateZ(0px); }
      50% { transform: rotateX(58deg) rotateZ(-32deg) translateZ(8px); }
    }
    @keyframes float3 {
      0%, 100% { transform: rotateX(58deg) rotateZ(-32deg) translateZ(0px); }
      50% { transform: rotateX(58deg) rotateZ(-32deg) translateZ(2px); }
    }
    @keyframes float4 {
      0%, 100% { transform: rotateX(58deg) rotateZ(-32deg) translateZ(0px); }
      50% { transform: rotateX(58deg) rotateZ(-32deg) translateZ(-6px); }
    }

    .layer-head {
      display: flex;
      justify-content: space-between;
      align-items: center;
    }

    .layer-tag {
      font-family: 'JetBrains Mono', monospace;
      font-size: 9px;
      letter-spacing: 0.2em;
      color: var(--gold);
      text-transform: uppercase;
    }

    .layer-status {
      width: 6px;
      height: 6px;
      border-radius: 50%;
      background: var(--gold-light);
      box-shadow: 0 0 8px var(--gold);
    }

    .layer-title {
      font-family: 'Cinzel', serif;
      font-size: 14px;
      letter-spacing: 0.12em;
      color: #ffffff;
      font-weight: 600;
    }

    .layer-meta {
      font-family: 'JetBrains Mono', monospace;
      font-size: 10px;
      color: var(--muted);
    }

    /* Animated Telemetry Strip */
    .telemetry-strip {
      position: relative;
      z-index: 5;
      max-width: 1320px;
      margin: 0 auto 50px;
      padding: 0 40px;
    }

    .strip-grid {
      display: grid;
      grid-template-columns: repeat(4, 1fr);
      border: 1px solid var(--border);
      background: rgba(10, 10, 14, 0.75);
      backdrop-filter: blur(12px);
    }

    .strip-cell {
      padding: 28px 26px;
      border-right: 1px solid var(--border);
      position: relative;
      transition: background 0.35s ease;
    }
    .strip-cell:last-child { border-right: none; }
    .strip-cell:hover { background: rgba(212, 175, 55, 0.03); }

    .cell-label {
      font-family: 'JetBrains Mono', monospace;
      font-size: 10px;
      letter-spacing: 0.2em;
      color: var(--muted);
      text-transform: uppercase;
      margin-bottom: 10px;
      display: flex;
      align-items: center;
      justify-content: space-between;
    }

    .cell-value {
      font-family: 'Cinzel', serif;
      font-size: 22px;
      color: #ffffff;
      font-weight: 600;
      letter-spacing: 0.06em;
      margin-bottom: 6px;
    }

    .cell-sub {
      font-family: 'JetBrains Mono', monospace;
      font-size: 11px;
      color: var(--gold);
    }

    /* Animated SVG Heartbeat / Pulse Line */
    .pulse-wave {
      width: 56px;
      height: 18px;
      overflow: visible;
    }
    .pulse-path {
      fill: none;
      stroke: var(--gold);
      stroke-width: 1.5;
      stroke-dasharray: 120;
      stroke-dashoffset: 120;
      animation: drawPulse 2.4s linear infinite;
    }
    @keyframes drawPulse {
      0% { stroke-dashoffset: 120; opacity: 0.2; }
      50% { stroke-dashoffset: 0; opacity: 1; }
      100% { stroke-dashoffset: -120; opacity: 0.2; }
    }

    /* Interactive Endpoints Showcase */
    .endpoints-section {
      position: relative;
      z-index: 5;
      max-width: 1320px;
      margin: 0 auto 60px;
      padding: 0 40px;
    }

    .section-header {
      display: flex;
      justify-content: space-between;
      align-items: flex-end;
      margin-bottom: 24px;
      padding-bottom: 14px;
      border-bottom: 1px solid var(--border);
    }

    .section-title {
      font-family: 'Cinzel', serif;
      font-size: 16px;
      letter-spacing: 0.24em;
      color: var(--gold-light);
      text-transform: uppercase;
    }

    .section-clock {
      font-family: 'JetBrains Mono', monospace;
      font-size: 11px;
      color: var(--muted);
      letter-spacing: 0.14em;
    }

    .endpoints-grid {
      display: grid;
      grid-template-columns: repeat(5, 1fr);
      gap: 16px;
    }

    .endpoint-card {
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      padding: 22px 20px;
      background: var(--surface);
      border: 1px solid var(--border);
      text-decoration: none;
      color: var(--text);
      min-height: 128px;
      position: relative;
      overflow: hidden;
      transition: all 0.35s cubic-bezier(0.25, 1, 0.5, 1);
    }

    .endpoint-card::after {
      content: '';
      position: absolute;
      bottom: 0;
      left: 0;
      width: 100%;
      height: 2px;
      background: linear-gradient(90deg, transparent, var(--gold), transparent);
      transform: scaleX(0);
      transition: transform 0.4s ease;
    }

    .endpoint-card:hover {
      border-color: var(--gold-dim);
      transform: translateY(-4px);
      box-shadow: 0 14px 30px rgba(0, 0, 0, 0.8);
    }
    .endpoint-card:hover::after {
      transform: scaleX(1);
    }

    .ep-top {
      display: flex;
      justify-content: space-between;
      align-items: center;
      color: var(--gold);
    }

    .ep-method {
      font-family: 'JetBrains Mono', monospace;
      font-size: 9px;
      letter-spacing: 0.18em;
      color: var(--muted);
      border: 1px solid var(--border);
      padding: 3px 8px;
    }

    .ep-name {
      font-size: 13px;
      font-weight: 500;
      letter-spacing: 0.08em;
      text-transform: uppercase;
      margin-top: 16px;
    }

    .ep-path {
      font-family: 'JetBrains Mono', monospace;
      font-size: 11px;
      color: var(--muted);
      margin-top: 4px;
    }

    .footer {
      position: relative;
      z-index: 5;
      max-width: 1320px;
      margin: 0 auto;
      padding: 28px 40px 40px;
      border-top: 1px solid var(--border);
      display: flex;
      justify-content: space-between;
      align-items: center;
      flex-wrap: wrap;
      gap: 16px;
      font-family: 'JetBrains Mono', monospace;
      font-size: 11px;
      color: var(--muted);
      letter-spacing: 0.1em;
    }
    .footer span { color: var(--gold); }

    @media (max-width: 960px) {
      .hero-stage { grid-template-columns: 1fr; text-align: center; padding: 30px 20px; }
      .editorial-left, .editorial-right { align-items: center; text-align: center; }
      .strip-grid { grid-template-columns: repeat(2, 1fr); }
      .endpoints-grid { grid-template-columns: repeat(2, 1fr); }
    }
    @media (max-width: 600px) {
      .strip-grid, .endpoints-grid { grid-template-columns: 1fr; }
      .nav-links { gap: 18px; }
    }
  </style>
</head>
<body>
  <div class="ambient-grid"></div>

  <!-- Luxury Header -->
  <nav class="navbar">
    <div class="nav-top">
      <a href="/api/info" target="_blank" class="nav-icon-btn" title="System Info">
        <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5">
          <circle cx="11" cy="11" r="8"/><path d="m21 21-4.3-4.3"/>
        </svg>
      </a>

      <div class="brand-center">
        <div class="brand-crest">
          <svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="#d4af37" stroke-width="1.4">
            <polygon points="12 2 22 8.5 22 15.5 12 22 2 15.5 2 8.5 12 2"/>
            <line x1="12" y1="22" x2="12" y2="15.5"/>
            <polyline points="22 8.5 12 15.5 2 8.5"/>
          </svg>
        </div>
        <div class="brand-name">DEVPULSE</div>
      </div>

      <div class="nav-right-group">
        <div class="live-pill">
          <span class="live-dot"></span>
          <span>OPERATIONAL</span>
        </div>
      </div>
    </div>

    <div class="nav-links">
      <a href="#architecture" class="active">Architecture</a>
      <a href="/docs" target="_blank">API Docs</a>
      <a href="/healthz" target="_blank">Liveness</a>
      <a href="/readyz" target="_blank">Readiness</a>
      <a href="/metrics" target="_blank">Prometheus</a>
      <a href="/api/info" target="_blank">Telemetry JSON</a>
    </div>
  </nav>

  <!-- Hero Stage with 3D Exploded Stack -->
  <section id="architecture" class="hero-stage">
    <div class="editorial-left">
      <div class="editorial-kicker">CLOUD NATIVE<br>KUBERNETES</div>
      <div class="editorial-sub">
        Zero-downtime container orchestration running on AWS EC2 with automated Terraform provisioning and multi-stage security.
      </div>
    </div>

    <div class="stack-viewport" id="stackViewport">
      <div class="axis-beam"></div>
      <div class="stack-3d" id="stack3d">
        <div class="layer-card layer-1" onclick="window.open('/docs', '_blank')">
          <div class="layer-head">
            <span class="layer-tag">LAYER 01 // APP</span>
            <span class="layer-status"></span>
          </div>
          <div class="layer-title">FASTAPI CORE</div>
          <div class="layer-meta">v2.0.0 • Non-Root Container</div>
        </div>

        <div class="layer-card layer-2" onclick="window.open('/healthz', '_blank')">
          <div class="layer-head">
            <span class="layer-tag">LAYER 02 // K8S</span>
            <span class="layer-status"></span>
          </div>
          <div class="layer-title">K3S & HELM</div>
          <div class="layer-meta">2 Active Replicas • Self-Healing</div>
        </div>

        <div class="layer-card layer-3" onclick="window.open('/metrics', '_blank')">
          <div class="layer-head">
            <span class="layer-tag">LAYER 03 // SEC</span>
            <span class="layer-status"></span>
          </div>
          <div class="layer-title">DEVSECOPS CI</div>
          <div class="layer-meta">Trivy 0 CVEs • Gitleaks Clean</div>
        </div>

        <div class="layer-card layer-4" onclick="window.open('/api/info', '_blank')">
          <div class="layer-head">
            <span class="layer-tag">LAYER 04 // CLOUD</span>
            <span class="layer-status"></span>
          </div>
          <div class="layer-title">AWS INFRASTRUCTURE</div>
          <div class="layer-meta">Terraform IaC • ECR + EC2 IAM</div>
        </div>
      </div>
    </div>

    <div class="editorial-right">
      <div class="editorial-kicker">REFINED<br>TO THE CORE</div>
      <div class="editorial-sub">
        Automated CI/CD pipeline verified via Trivy, Gitleaks, and AWS IAM Role integration.
      </div>
      <a href="/docs" target="_blank" class="gold-cta-btn">
        <span>INSPECT SYSTEM</span>
      </a>
    </div>
  </section>

  <!-- Live Telemetry Strip -->
  <section class="telemetry-strip">
    <div class="strip-grid">
      <div class="strip-cell">
        <div class="cell-label">
          <span>INFRASTRUCTURE</span>
          <svg class="pulse-wave" viewBox="0 0 60 20">
            <polyline class="pulse-path" points="0,10 15,10 20,3 26,17 32,6 37,10 60,10"/>
          </svg>
        </div>
        <div class="cell-value">AWS EC2</div>
        <div class="cell-sub">ap-southeast-2 • Terraform</div>
      </div>

      <div class="strip-cell">
        <div class="cell-label">
          <span>ORCHESTRATION</span>
          <svg class="pulse-wave" viewBox="0 0 60 20">
            <polyline class="pulse-path" points="0,10 18,10 23,4 28,16 34,8 40,10 60,10"/>
          </svg>
        </div>
        <div class="cell-value">K3S CLUSTER</div>
        <div class="cell-sub">Helm v3 • 2/2 Pods Ready</div>
      </div>

      <div class="strip-cell">
        <div class="cell-label">
          <span>REGISTRY</span>
          <svg class="pulse-wave" viewBox="0 0 60 20">
            <polyline class="pulse-path" points="0,10 14,10 20,2 25,18 31,5 36,10 60,10"/>
          </svg>
        </div>
        <div class="cell-value">AWS ECR</div>
        <div class="cell-sub">IAM Role Authenticated</div>
      </div>

      <div class="strip-cell">
        <div class="cell-label">
          <span>SECURITY</span>
          <svg class="pulse-wave" viewBox="0 0 60 20">
            <polyline class="pulse-path" points="0,10 16,10 22,3 27,17 33,6 38,10 60,10"/>
          </svg>
        </div>
        <div class="cell-value">0 CRITICAL</div>
        <div class="cell-sub">Trivy & Gitleaks Verified</div>
      </div>
    </div>
  </section>

  <!-- Interactive Endpoints -->
  <section class="endpoints-section">
    <div class="section-header">
      <div class="section-title">SYSTEM INTERFACES</div>
      <div class="section-clock" id="utcClock">UTC --:--:--</div>
    </div>

    <div class="endpoints-grid">
      <a href="/docs" target="_blank" class="endpoint-card">
        <div class="ep-top">
          <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5">
            <path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><polyline points="14 2 14 8 20 8"/>
          </svg>
          <span class="ep-method">UI</span>
        </div>
        <div>
          <div class="ep-name">Swagger API</div>
          <div class="ep-path">/docs</div>
        </div>
      </a>

      <a href="/healthz" target="_blank" class="endpoint-card">
        <div class="ep-top">
          <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5">
            <polyline points="22 12 18 12 15 21 9 3 6 12 2 12"/>
          </svg>
          <span class="ep-method">GET</span>
        </div>
        <div>
          <div class="ep-name">Liveness Probe</div>
          <div class="ep-path">/healthz</div>
        </div>
      </a>

      <a href="/readyz" target="_blank" class="endpoint-card">
        <div class="ep-top">
          <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5">
            <circle cx="12" cy="12" r="10"/><polyline points="12 6 12 12 16 14"/>
          </svg>
          <span class="ep-method">GET</span>
        </div>
        <div>
          <div class="ep-name">Readiness Probe</div>
          <div class="ep-path">/readyz</div>
        </div>
      </a>

      <a href="/metrics" target="_blank" class="endpoint-card">
        <div class="ep-top">
          <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5">
            <line x1="18" y1="20" x2="18" y2="10"/><line x1="12" y1="20" x2="12" y2="4"/><line x1="6" y1="20" x2="6" y2="14"/>
          </svg>
          <span class="ep-method">PROM</span>
        </div>
        <div>
          <div class="ep-name">Metrics Stream</div>
          <div class="ep-path">/metrics</div>
        </div>
      </a>

      <a href="/api/info" target="_blank" class="endpoint-card">
        <div class="ep-top">
          <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5">
            <polyline points="16 18 22 12 16 6"/><polyline points="8 6 2 12 8 18"/>
          </svg>
          <span class="ep-method">JSON</span>
        </div>
        <div>
          <div class="ep-name">Cluster Telemetry</div>
          <div class="ep-path">/api/info</div>
        </div>
      </a>
    </div>
  </section>

  <footer class="footer">
    <div>DEVPULSE CLOUD OPERATIONS // <span>VERSION 2.0.0</span></div>
    <div>TERRAFORM • GITHUB ACTIONS • AWS ECR • KUBERNETES K3S</div>
  </footer>

  <script>
    // Subtle 3D Parallax on Mouse Move over Exploded Stack
    const viewport = document.getElementById('stackViewport');
    const stack3d = document.getElementById('stack3d');

    viewport.addEventListener('mousemove', (e) => {
      const rect = viewport.getBoundingClientRect();
      const x = (e.clientX - rect.left) / rect.width - 0.5;
      const y = (e.clientY - rect.top) / rect.height - 0.5;
      stack3d.style.transform = `rotateY(${x * 16}deg) rotateX(${-y * 12}deg)`;
    });

    viewport.addEventListener('mouseleave', () => {
      stack3d.style.transform = 'rotateY(0deg) rotateX(0deg)';
    });

    // Live UTC Clock
    function updateClock() {
      const now = new Date();
      document.getElementById('utcClock').textContent = 'UTC ' + now.toISOString().substring(11, 19);
    }
    setInterval(updateClock, 1000);
    updateClock();
  </script>
</body>
</html>
"""

@app.get("/", response_class=HTMLResponse)
def home():
    return HTMLResponse(content=DASHBOARD_HTML, status_code=200)

@app.get("/api/info")
def api_info():
    return {
        "status": "online",
        "service": "DevPulse Monitor",
        "version": "2.0.0",
        "environment": "production",
        "cloud": "AWS (ap-southeast-2)",
        "orchestrator": "Kubernetes (K3s)",
        "message": "DevOps End-to-End Pipeline is Live!"
    }

# Kubernetes Liveness Probe
@app.get("/healthz", status_code=status.HTTP_200_OK)
def health_check():
    return {"status": "healthy", "timestamp": time.time()}

# Kubernetes Readiness Probe
@app.get("/readyz", status_code=status.HTTP_200_OK)
def readiness_check():
    return {"status": "ready"}
