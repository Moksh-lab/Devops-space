from fastapi import FastAPI, status
from fastapi.responses import HTMLResponse
from prometheus_fastapi_instrumentator import Instrumentator
import time

app = FastAPI(
    title="DevPulse Cloud Health Monitor",
    description="DevOps Microservice with Cloud-Native Monitoring & GitOps",
    version="1.1.0"
)

# Prometheus metrics setup (automatically exposes /metrics)
Instrumentator().instrument(app).expose(app)

DASHBOARD_HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>DevPulse // Royal Cloud Operations</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@300;400;600;700;800&family=JetBrains+Mono:wght@400;600&display=swap" rel="stylesheet">
  <style>
    * { margin: 0; padding: 0; box-sizing: border-box; }
    :root {
      --bg: #06070d;
      --card-bg: rgba(14, 17, 33, 0.75);
      --card-border: rgba(99, 102, 241, 0.25);
      --neon-cyan: #00f2fe;
      --neon-purple: #b537f2;
      --neon-emerald: #00ffa3;
      --neon-amber: #ffaa00;
      --text: #f0f4fc;
      --text-muted: #8b9bb4;
    }
    body {
      background-color: var(--bg);
      color: var(--text);
      font-family: 'Plus Jakarta Sans', sans-serif;
      min-height: 100vh;
      overflow-x: hidden;
      background-image: 
        radial-gradient(circle at 15% 20%, rgba(181, 55, 242, 0.18) 0%, transparent 40%),
        radial-gradient(circle at 85% 15%, rgba(0, 242, 254, 0.16) 0%, transparent 45%),
        radial-gradient(circle at 50% 85%, rgba(0, 255, 163, 0.12) 0%, transparent 50%),
        linear-gradient(180deg, #06070d 0%, #0a0c16 100%);
      display: flex;
      flex-direction: column;
      align-items: center;
      padding: 40px 20px;
    }
    .container {
      width: 100%;
      max-width: 1100px;
    }
    /* Header */
    .header {
      display: flex;
      justify-content: space-between;
      align-items: center;
      padding: 24px 32px;
      background: var(--card-bg);
      backdrop-filter: blur(16px);
      border: 1px solid var(--card-border);
      border-radius: 20px;
      box-shadow: 0 10px 40px rgba(0,0,0,0.5), 0 0 30px rgba(181, 55, 242, 0.15);
      margin-bottom: 28px;
    }
    .brand {
      display: flex;
      align-items: center;
      gap: 16px;
    }
    .logo-gem {
      width: 48px;
      height: 48px;
      border-radius: 14px;
      background: linear-gradient(135deg, var(--neon-cyan), var(--neon-purple));
      display: flex;
      align-items: center;
      justify-content: center;
      font-weight: 800;
      font-size: 24px;
      color: #fff;
      box-shadow: 0 0 25px rgba(0, 242, 254, 0.6);
      animation: neon-pulse 3s infinite alternate;
    }
    @keyframes neon-pulse {
      0% { box-shadow: 0 0 20px rgba(0, 242, 254, 0.5); }
      100% { box-shadow: 0 0 35px rgba(181, 55, 242, 0.8), 0 0 15px rgba(0, 242, 254, 0.6); }
    }
    .brand h1 {
      font-size: 26px;
      font-weight: 800;
      letter-spacing: -0.5px;
      background: linear-gradient(90deg, #fff, #99e6ff, #d988ff);
      -webkit-background-clip: text;
      -webkit-text-fill-color: transparent;
    }
    .brand p {
      font-size: 13px;
      color: var(--text-muted);
      font-family: 'JetBrains Mono', monospace;
    }
    .badge-status {
      display: inline-flex;
      align-items: center;
      gap: 8px;
      padding: 8px 18px;
      background: rgba(0, 255, 163, 0.08);
      border: 1px solid rgba(0, 255, 163, 0.35);
      border-radius: 999px;
      font-size: 13px;
      font-weight: 600;
      color: var(--neon-emerald);
      box-shadow: 0 0 18px rgba(0, 255, 163, 0.25);
    }
    .status-dot {
      width: 10px;
      height: 10px;
      border-radius: 50%;
      background: var(--neon-emerald);
      box-shadow: 0 0 12px var(--neon-emerald);
      animation: blink 1.6s infinite ease-in-out;
    }
    @keyframes blink {
      0%, 100% { opacity: 1; transform: scale(1); }
      50% { opacity: 0.4; transform: scale(0.85); }
    }
    /* Hero Banner */
    .hero-banner {
      background: linear-gradient(135deg, rgba(20, 24, 48, 0.8) 0%, rgba(12, 14, 28, 0.9) 100%);
      border: 1px solid rgba(0, 242, 254, 0.3);
      border-radius: 20px;
      padding: 30px;
      margin-bottom: 28px;
      position: relative;
      overflow: hidden;
      box-shadow: 0 0 40px rgba(0, 242, 254, 0.1);
    }
    .hero-banner::before {
      content: '';
      position: absolute;
      top: -50%;
      right: -20%;
      width: 400px;
      height: 400px;
      background: radial-gradient(circle, rgba(181, 55, 242, 0.25) 0%, transparent 60%);
      pointer-events: none;
    }
    .hero-title {
      font-size: 20px;
      font-weight: 700;
      color: #fff;
      margin-bottom: 8px;
    }
    .hero-desc {
      color: var(--text-muted);
      font-size: 14px;
      line-height: 1.6;
      max-width: 800px;
    }
    /* Grid */
    .grid {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(240px, 1fr));
      gap: 20px;
      margin-bottom: 28px;
    }
    .card {
      background: var(--card-bg);
      backdrop-filter: blur(14px);
      border: 1px solid var(--card-border);
      border-radius: 18px;
      padding: 22px;
      transition: all 0.3s ease;
      position: relative;
    }
    .card:hover {
      transform: translateY(-4px);
      border-color: var(--neon-cyan);
      box-shadow: 0 12px 30px rgba(0,0,0,0.6), 0 0 25px rgba(0, 242, 254, 0.25);
    }
    .card-label {
      font-size: 11px;
      text-transform: uppercase;
      font-family: 'JetBrains Mono', monospace;
      letter-spacing: 1.2px;
      color: var(--text-muted);
      margin-bottom: 8px;
    }
    .card-value {
      font-size: 22px;
      font-weight: 800;
      color: #fff;
      margin-bottom: 6px;
    }
    .card-detail {
      font-size: 12px;
      color: var(--neon-cyan);
      font-family: 'JetBrains Mono', monospace;
    }
    /* Action Buttons */
    .actions-grid {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
      gap: 16px;
      margin-bottom: 30px;
    }
    .neon-btn {
      display: flex;
      align-items: center;
      justify-content: center;
      gap: 10px;
      padding: 16px 20px;
      background: rgba(18, 22, 45, 0.85);
      border: 1px solid var(--card-border);
      border-radius: 14px;
      color: #fff;
      text-decoration: none;
      font-size: 14px;
      font-weight: 600;
      transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
      position: relative;
      overflow: hidden;
    }
    .neon-btn:hover {
      border-color: var(--neon-purple);
      color: #fff;
      transform: translateY(-3px);
      box-shadow: 0 8px 24px rgba(0,0,0,0.5), 0 0 25px rgba(181, 55, 242, 0.4);
    }
    .neon-btn.primary {
      background: linear-gradient(135deg, rgba(0, 242, 254, 0.15), rgba(181, 55, 242, 0.25));
      border-color: rgba(0, 242, 254, 0.5);
    }
    .neon-btn.primary:hover {
      box-shadow: 0 8px 25px rgba(0, 242, 254, 0.4);
    }
    /* Pipeline Visualizer */
    .pipeline-wrapper {
      background: var(--card-bg);
      border: 1px solid var(--card-border);
      border-radius: 20px;
      padding: 24px 30px;
      box-shadow: 0 10px 30px rgba(0,0,0,0.4);
    }
    .pipeline-title {
      font-size: 14px;
      font-family: 'JetBrains Mono', monospace;
      color: var(--text-muted);
      margin-bottom: 18px;
      display: flex;
      align-items: center;
      gap: 10px;
    }
    .pipeline-steps {
      display: flex;
      justify-content: space-between;
      flex-wrap: wrap;
      gap: 12px;
      position: relative;
    }
    .step {
      flex: 1;
      min-width: 140px;
      padding: 14px;
      background: rgba(255, 255, 255, 0.03);
      border: 1px solid rgba(255, 255, 255, 0.08);
      border-radius: 12px;
      text-align: center;
      font-size: 12px;
      font-weight: 600;
      color: #cad5e2;
      transition: all 0.3s ease;
    }
    .step.active {
      border-color: var(--neon-emerald);
      color: var(--neon-emerald);
      background: rgba(0, 255, 163, 0.05);
      box-shadow: 0 0 15px rgba(0, 255, 163, 0.2);
    }
    .footer {
      margin-top: 36px;
      text-align: center;
      color: var(--text-muted);
      font-size: 13px;
      font-family: 'JetBrains Mono', monospace;
    }
    .footer span { color: var(--neon-cyan); }
  </style>
</head>
<body>

  <div class="container">
    <!-- Header -->
    <header class="header">
      <div class="brand">
        <div class="logo-gem">⚡</div>
        <div>
          <h1>DEVPULSE</h1>
          <p>CLOUD OPERATIONS & MONITORING</p>
        </div>
      </div>
      <div class="badge-status">
        <div class="status-dot"></div>
        <span>ALL SYSTEMS OPERATIONAL</span>
      </div>
    </header>

    <!-- Hero Card -->
    <div class="hero-banner">
      <div class="hero-title">🚀 Enterprise Cloud-Native DevSecOps Cluster</div>
      <div class="hero-desc">
        Real-time telemetry and automated deployment monitoring. Powered by <b>AWS</b>, 
        containerized with <b>Docker Multi-Stage</b>, verified via <b>Trivy & Gitleaks</b>, 
        and orchestrated by <b>Kubernetes (K3s)</b> through <b>Helm</b>.
      </div>
    </div>

    <!-- Live Telemetry Grid -->
    <div class="grid">
      <div class="card">
        <div class="card-label">CLOUD INFRASTRUCTURE</div>
        <div class="card-value">AWS EC2</div>
        <div class="card-detail">Region: ap-southeast-2 (Sydney)</div>
      </div>

      <div class="card">
        <div class="card-label">CONTAINER REGISTRY</div>
        <div class="card-value">AWS ECR</div>
        <div class="card-detail">Repo: devpulse:latest</div>
      </div>

      <div class="card">
        <div class="card-label">KUBERNETES CLUSTER</div>
        <div class="card-value">K3s Ready</div>
        <div class="card-detail">Active Replicas: 2 Pods</div>
      </div>

      <div class="card">
        <div class="card-label">DEVSECOPS SECURITY</div>
        <div class="card-value">0 CVEs</div>
        <div class="card-detail">Trivy + Gitleaks Verified</div>
      </div>
    </div>

    <!-- Interactive Quick Links -->
    <div class="actions-grid">
      <a href="/docs" target="_blank" class="neon-btn primary">
        <span>📘</span> Swagger API Docs
      </a>
      <a href="/healthz" target="_blank" class="neon-btn">
        <span>❤️</span> K8s Liveness Probe
      </a>
      <a href="/readyz" target="_blank" class="neon-btn">
        <span>🎯</span> K8s Readiness Probe
      </a>
      <a href="/metrics" target="_blank" class="neon-btn">
        <span>📈</span> Prometheus Metrics
      </a>
      <a href="/api/info" target="_blank" class="neon-btn">
        <span>⚡</span> Raw JSON API
      </a>
    </div>

    <!-- Architecture Visualizer -->
    <div class="pipeline-wrapper">
      <div class="pipeline-title">
        <span>⚡</span> AUTOMATED DEPLOYMENT LIFECYCLE
      </div>
      <div class="pipeline-steps">
        <div class="step active">1. Git Commit</div>
        <div class="step active">2. Gitleaks Scan</div>
        <div class="step active">3. Trivy Security</div>
        <div class="step active">4. AWS ECR Push</div>
        <div class="step active">5. K8s Helm Sync</div>
        <div class="step active">6. Prometheus Live</div>
      </div>
    </div>

    <footer class="footer">
      Architecture: <span>AWS EC2 + ECR</span> • IaC: <span>Terraform</span> • Orchestration: <span>Kubernetes K3s</span> • Monitoring: <span>Prometheus</span>
    </footer>
  </div>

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
        "version": "1.1.0",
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
