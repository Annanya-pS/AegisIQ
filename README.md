<div align="center" id="top">

<img src="https://github.com/Annanya-pS/AegisIQ/assets/13554167/20af8286-b386-44a5-9a83-3be1365139c3" alt="AegisIQ Logo" width="80">

####

![GitHub Release](https://img.shields.io/github/v/release/Annanya-pS/AegisIQ?style=flat&logo=github)

</div>

# 🛡️ AegisIQ – Automated Due-Diligence & Risk Intelligence System

**AegisIQ is an enterprise intelligence platform that decomposes complex business, regulatory, and market questions into verifiable claims, gathers multi-source evidence, validates findings, and produces confidence-scored intelligence briefs for decision-makers.**

## Overview

### Business Problem

Organizations face critical challenges when making strategic decisions:

- **Information Overload**: Manual due-diligence processes require weeks of analyst time to synthesize information from dozens of sources
- **Verification Gaps**: Traditional research methods struggle to validate claims across multiple data sources, leading to incomplete or biased intelligence
- **Time-to-Decision Delays**: Complex questions about market conditions, regulatory compliance, competitive landscapes, or risk factors cannot be answered quickly enough for agile decision-making
- **Confidence Uncertainty**: Decision-makers lack visibility into the reliability and source diversity of the intelligence they receive

AegisIQ addresses these challenges by automating the intelligence gathering, validation, and synthesis pipeline while maintaining transparency and confidence scoring throughout the process.

### Why Existing Approaches Fail

**Single-Turn RAG Systems**:
- Retrieve information once and generate answers without iterative validation
- Cannot decompose complex questions into sub-claims for systematic verification
- Lack multi-source cross-validation mechanisms
- Provide no confidence scoring or evidence quality metrics

**Traditional Web Search**:
- Returns ranked lists without synthesis or claim validation
- Requires manual aggregation and fact-checking
- No systematic approach to source diversity or bias detection
- Time-intensive and prone to human error

**LLM-Only Solutions**:
- Trained on potentially outdated information, leading to hallucinations
- Token limitations prevent comprehensive analysis of complex topics
- No mechanism to verify claims against current, real-world data
- Single-source reasoning without evidence aggregation

**Manual Research Processes**:
- Weeks of analyst time per investigation
- Inconsistent methodologies across teams
- High cost and resource requirements
- Subject to human bias and fatigue

## System Architecture

AegisIQ employs a multi-agent architecture that decomposes intelligence tasks into structured workflows:

### Core Components

1. **Question Decomposition Agent**: Breaks down strategic questions into verifiable sub-claims and research queries
2. **Evidence Collection Agents**: Parallelized agents that gather information from multiple sources (web, local documents, APIs)
3. **Validation Engine**: Cross-references claims across sources, identifies contradictions, and assesses source reliability
4. **Synthesis Agent**: Aggregates validated findings into structured intelligence briefs with confidence scores
5. **Confidence Scoring System**: Assigns reliability metrics based on source diversity, claim consistency, and evidence quality

### Intelligence Pipeline

```
Strategic Question Input
    ↓
Question Decomposition → [Sub-claim 1, Sub-claim 2, ..., Sub-claim N]
    ↓
Parallel Evidence Collection → [Source A, Source B, ..., Source M] per sub-claim
    ↓
Cross-Validation & Contradiction Detection
    ↓
Confidence Scoring per Claim
    ↓
Synthesis → Intelligence Brief with Evidence Trails
```

### Workflow Stages

1. **Decomposition**: Strategic questions are broken into discrete, verifiable claims
2. **Evidence Collection**: Multi-source gathering from web, documents, databases, and APIs
3. **Validation**: Cross-reference findings, identify contradictions, assess source reliability
4. **Synthesis**: Aggregate validated findings into structured briefs with citations
5. **Confidence Scoring**: Assign reliability metrics to each claim and overall brief

## Trust, Validation, and Confidence Scoring

### Source Diversity
- Aggregates information from 20+ sources per investigation
- Reduces single-source bias by requiring multiple independent confirmations
- Tracks source provenance for auditability

### Claim Validation
- Cross-references claims across multiple sources
- Identifies contradictions and conflicting information
- Flags low-confidence claims for human review

### Confidence Metrics
- **High Confidence**: Multiple independent sources confirm the claim
- **Medium Confidence**: Some sources confirm, but limited diversity
- **Low Confidence**: Single source or contradictory evidence
- **Unverified**: Insufficient evidence to validate or refute

### Transparency
- Full citation trails for all claims
- Source attribution and timestamps
- Evidence quality indicators
- Contradiction flags and unresolved questions

## Failure Modes and Limitations

### Known Limitations

1. **Source Quality Dependency**: Intelligence quality depends on available source quality. Low-quality or biased sources can propagate errors.

2. **Temporal Limitations**: Information may become outdated between collection and synthesis. Real-time data requires continuous monitoring.

3. **Contradiction Resolution**: When sources conflict, the system flags contradictions but may not definitively resolve them without human judgment.

4. **Complexity Boundaries**: Extremely nuanced or domain-specific questions may require specialized expertise beyond automated analysis.

5. **Hallucination Risk**: While multi-source validation reduces hallucination risk, LLM-generated summaries may still contain errors.

6. **Bias Propagation**: If source ecosystems are biased, the system may reflect those biases despite multi-source aggregation.

### Mitigation Strategies

- **Human-in-the-Loop Review**: Low-confidence claims and contradictions are flagged for human verification
- **Source Quality Filters**: Configurable filters to prioritize high-reliability sources
- **Continuous Validation**: Re-validation workflows for time-sensitive intelligence
- **Audit Trails**: Complete logs of evidence collection and validation steps

## Ethical Boundaries and Human-in-the-Loop

### Ethical Guidelines

1. **Transparency**: All intelligence briefs include source citations and confidence scores
2. **Bias Awareness**: System flags potential bias indicators and source diversity issues
3. **Human Oversight**: Critical decisions require human review of low-confidence or contradictory findings
4. **Accountability**: Full audit trails enable accountability for intelligence-based decisions

### Human-in-the-Loop Requirements

- **Review Low-Confidence Claims**: Claims with insufficient evidence require human verification
- **Resolve Contradictions**: Conflicting evidence must be reviewed by domain experts
- **Validate Critical Findings**: High-stakes decisions require human confirmation
- **Calibrate Confidence Scores**: Human feedback improves confidence scoring accuracy

## Features

- 🔍 **Multi-Source Evidence Collection**: Aggregates information from web, local documents, databases, and APIs
- ✅ **Claim Validation**: Cross-references findings across sources to verify claims
- 📊 **Confidence Scoring**: Assigns reliability metrics to each claim and overall brief
- 📝 **Structured Intelligence Briefs**: Produces formatted reports with citations and evidence trails
- 🖼️ **Evidence Visualization**: Smart image and document extraction for supporting evidence
- 📜 **Comprehensive Analysis**: Generates detailed briefs exceeding 2,000 words
- 🌐 **Source Diversity**: Aggregates 20+ sources per investigation for objective conclusions
- 🖥️ **Enterprise Workspace Interface**: Production-ready NextJS frontend with workflow-oriented UI
- 🔍 **JavaScript-Enabled Scraping**: Handles dynamic web content and modern sites
- 📂 **Context Memory**: Maintains investigation context throughout multi-stage workflows
- 📄 **Export Formats**: Export briefs to PDF, Word, Markdown, and other formats
- 🔧 **MCP Integration**: Connect to specialized data sources via Model Context Protocol

## 📖 Documentation

See the [Documentation](#) for:
- Installation and setup guides
- Configuration and customization options
- How-To examples
- Full API references

## ⚙️ Getting Started

### Installation

1. Install Python 3.11 or later. [Guide](https://www.tutorialsteacher.com/python/install-python).
2. Clone the project and navigate to the directory:

    ```bash
    git clone https://github.com/Annanya-pS/AegisIQ.git
    cd gpt-researcher
    ```

3. Set up API keys by exporting them or storing them in a `.env` file.

    ```bash
    export OPENAI_API_KEY={Your OpenAI API Key here}
    export TAVILY_API_KEY={Your Tavily API Key here}
    ```

    For custom OpenAI-compatible APIs (e.g., local models, other providers), you can also set:
    
    ```bash
    export OPENAI_BASE_URL={Your custom API base URL here}
    ```

4. Install dependencies and start the server:

    ```bash
    pip install -r requirements.txt
    python -m uvicorn main:app --reload
    ```

Visit [http://localhost:8000](http://localhost:8000) to start.

For other setups (e.g., Poetry or virtual environments), check the [Getting Started page](#).

## Run as PIP package
```bash
pip install gpt-researcher

```
### Example Usage:
```python
...
from gpt_researcher import GPTResearcher

query = "What are the regulatory risks for entering the European fintech market?"
researcher = GPTResearcher(query=query)
# Conduct investigation on the given query
research_result = await researcher.conduct_research()
# Generate intelligence brief
report = await researcher.write_report()
...
```

**For more examples and configurations, please refer to the [PIP documentation](#) page.**

### 🔧 MCP Client
AegisIQ supports MCP integration to connect with specialized data sources like GitHub repositories, databases, and custom APIs. This enables intelligence gathering from structured data sources alongside web search.

```bash
export RETRIEVER=tavily,mcp  # Enable hybrid web + MCP intelligence gathering
```

```python
from gpt_researcher import GPTResearcher
import asyncio
import os

async def mcp_intelligence_example():
    # Enable MCP with web search
    os.environ["RETRIEVER"] = "tavily,mcp"
    
    researcher = GPTResearcher(
        query="What are the compliance requirements for data processing in GDPR jurisdictions?",
        mcp_configs=[
            {
                "name": "github",
                "command": "npx",
                "args": ["-y", "@modelcontextprotocol/server-github"],
                "env": {"GITHUB_TOKEN": os.getenv("GITHUB_TOKEN")}
            }
        ]
    )
    
    research_result = await researcher.conduct_research()
    report = await researcher.write_report()
    return report
```

> For comprehensive MCP documentation and advanced examples, visit the [MCP Integration Guide](#).

## ✨ Deep Research

AegisIQ includes Deep Research - an advanced recursive investigation workflow that explores topics with agentic depth and breadth. This feature employs a tree-like exploration pattern, diving deeper into subtopics while maintaining a comprehensive view of the investigation subject.

- 🌳 Tree-like exploration with configurable depth and breadth
- ⚡️ Concurrent processing for faster results
- 🤝 Smart context management across investigation branches
- ⏱️ Takes ~5 minutes per deep investigation
- 💰 Costs ~$0.4 per investigation (using `o3-mini` on "high" reasoning effort)

[Learn more about Deep Research](#) in our documentation.

## Run with Docker

> **Step 1** - [Install Docker](#)

> **Step 2** - Clone the '.env.example' file, add your API Keys to the cloned file and save the file as '.env'

> **Step 3** - Within the docker-compose file comment out services that you don't want to run with Docker.

```bash
docker-compose up --build
```

If that doesn't work, try running it without the dash:
```bash
docker compose up --build
```

> **Step 4** - By default, if you haven't uncommented anything in your docker-compose file, this flow will start 2 processes:
 - the Python server running on localhost:8000<br>
 - the React app running on localhost:3000<br>

Visit localhost:3000 on any browser to access the AegisIQ workspace.


## 📄 Intelligence Gathering from Local Documents

You can instruct AegisIQ to run investigations based on your local documents. Currently supported file formats are: PDF, plain text, CSV, Excel, Markdown, PowerPoint, and Word documents.

Step 1: Add the env variable `DOC_PATH` pointing to the folder where your documents are located.

```bash
export DOC_PATH="./my-docs"
```

Step 2: 
 - If you're running the frontend app on localhost:8000, simply select "My Documents" from the "Report Source" Dropdown Options.
 - If you're running AegisIQ with the [PIP package](#), pass the `report_source` argument as "local" when you instantiate the `GPTResearcher` class [code sample here](#).


## 🤖 MCP Server

We've moved our MCP server to a dedicated repository: [gptr-mcp](https://github.com/Annanya-pS/AegisIQ).

The AegisIQ MCP Server enables AI applications like Claude to conduct deep investigations. While LLM apps can access web search tools with MCP, AegisIQ MCP delivers deeper, more reliable intelligence results.

Features:
- Deep investigation capabilities for AI assistants
- Higher quality information with optimized context usage
- Comprehensive results with better reasoning for LLMs
- Claude Desktop integration

For detailed installation and usage instructions, please visit the [official repository](https://github.com/Annanya-pS/AegisIQ).


## 👪 Multi-Agent Assistant
As AI evolves from prompt engineering and RAG to multi-agent systems, we're excited to introduce our new multi-agent assistant built with [LangGraph](https://python.langchain.com/v0.1/docs/langgraph/).

By using LangGraph, the investigation process can be significantly improved in depth and quality by leveraging multiple agents with specialized skills. Inspired by the recent [STORM](https://arxiv.org/abs/2402.14207) paper, this project showcases how a team of AI agents can work together to conduct investigations on a given topic, from planning to publication.

An average run generates a 5-6 page intelligence brief in multiple formats such as PDF, Docx and Markdown.

Check it out [here](https://github.com/Annanya-pS/AegisIQ/tree/master/multi_agents) or head over to our [documentation](#) for more information.

## 🖥️ Frontend Applications

AegisIQ features an enterprise workspace interface designed for intelligence workflows. The frontend offers:

- Strategic input panel for defining investigation questions
- Real-time investigation timeline tracking (Decomposition → Evidence Collection → Validation → Synthesis)
- Evidence and confidence panel with source attribution
- Structured intelligence brief display with citations

Two deployment options are available:
1. A lightweight static frontend served by FastAPI
2. A feature-rich NextJS application for advanced functionality

For detailed setup instructions and more information about the frontend features, please visit our [documentation page](#).

## 🚀 Contributing
We highly welcome contributions! Please check out [contributing](https://github.com/Annanya-pS/AegisIQ/blob/master/CONTRIBUTING.md) if you're interested.

Please check out our roadmap page if you're interested in joining our mission.
<a href="https://github.com/Annanya-pS/AegisIQ/graphs/contributors">
  <img src="https://contrib.rocks/image?repo=Annanya-pS/AegisIQ" />
</a>
## ✉️ Support / Contact us
- Author Email: assaf.elovic@gmail.com

## 🛡 Disclaimer

This project, AegisIQ, is an enterprise intelligence platform provided "as-is" without any warranty, express or implied. The system is designed to assist decision-makers by automating evidence gathering and validation, but all intelligence outputs should be reviewed by qualified professionals before making critical business decisions.

**Important Limitations**:
1. Intelligence quality depends on source quality and availability. The system aggregates multiple sources to reduce incorrect information, but cannot guarantee absolute accuracy.
2. Confidence scores are estimates based on source diversity and claim consistency. They should not be treated as definitive reliability metrics.
3. Contradictory evidence and low-confidence claims require human review. The system flags these for attention but does not resolve them automatically.
4. This tool is designed to augment, not replace, human expertise. Critical decisions should always involve qualified domain experts.

---

<p align="center">
<a href="https://star-history.com/#Annanya-pS/AegisIQ">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/svg?repos=Annanya-pS/AegisIQ&type=Date&theme=dark" />
    <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/svg?repos=Annanya-pS/AegisIQ&type=Date" />
    <img alt="Star History Chart" src="https://api.star-history.com/svg?repos=Annanya-pS/AegisIQ&type=Date" />
  </picture>
</a>
</p>


<p align="right">
  <a href="#top">⬆️ Back to Top</a>
</p>
