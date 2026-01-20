# Frontend Application

This frontend project provides the enterprise workspace interface for AegisIQ, an automated due-diligence and risk intelligence system. It offers two deployment options to suit different needs and environments.

## Option 1: Static Frontend (FastAPI)

A lightweight solution using FastAPI to serve static files.

#### Prerequisites
- Python 3.11+
- pip

#### Setup and Running

1. Install required packages:
   ```
   pip install -r requirements.txt
   ```

2. Start the server:
   ```
   python -m uvicorn main:app
   ```

3. Access at `http://localhost:8000`

#### Demo
<!-- Demo video placeholder -->

## Option 2: NextJS Frontend

A more robust solution with enhanced features and performance.

#### Prerequisites
- Node.js (v18.17.0 recommended)
- npm

#### Setup and Running

1. Navigate to NextJS directory:
   ```
   cd nextjs
   ```

2. Set up Node.js:
   ```
   nvm install 18.17.0
   nvm use v18.17.0
   ```

3. Install dependencies:
   ```
   npm install --legacy-peer-deps
   ```

4. Start development server:
   ```
   npm run dev
   ```

5. Access at `http://localhost:3000`

Note: Requires backend server on `localhost:8000` as detailed in option 1.

#### Demo
<!-- Demo video placeholder -->

## Choosing an Option

- Static Frontend: Quick setup, lightweight deployment.
- NextJS Frontend: Feature-rich, scalable, better performance and SEO.

For production, NextJS is recommended.

## Frontend Features

The AegisIQ workspace interface provides:

1. Strategic Input Panel: Define investigation questions with enterprise-focused workflow.
2. Investigation Timeline: Real-time tracking of decomposition → evidence collection → validation → synthesis stages.
3. Evidence & Confidence Panel: Source attribution and confidence scoring for all claims.
4. Intelligence Brief Display: Structured presentation of findings with citations and evidence trails.
5. Responsive Design: Optimal experience across desktop and mobile devices.

These features support enterprise intelligence workflows, enabling decision-makers to review validated intelligence briefs with full transparency into source quality and confidence metrics.