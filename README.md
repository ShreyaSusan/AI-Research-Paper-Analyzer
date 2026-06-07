# AI-Powered Research Gap Analyzer

## Overview

AI-Powered Research Gap Analyzer is a research assistance platform that helps users analyze academic papers, compare research findings, identify research gaps, and generate evidence-backed explanations.

The system allows users to organize papers into projects and batches, upload PDF research papers, extract and process content, perform AI-driven analysis, compare methodologies and limitations across papers, and generate consolidated research gaps.

---

## Features

### Project Management

* Create, update, view, and delete research projects
* Organize research work into separate projects

### Batch Management

* Create batches within projects
* Group related research papers together

### Paper Management

* Upload PDF research papers
* Extract text from uploaded PDFs
* Generate and store paper chunks for processing and evidence tracing

### AI Analysis

* Analyze research papers using Large Language Models
* Generate:

  * Summary
  * Methodology
  * Limitations
  * Future Work
  * Keywords

### Comparison Engine

* Compare analyzed papers
* Identify similarities and differences in:

  * Methodologies
  * Limitations
  * Future work directions

### Research Gap Generation

* Generate consolidated research gaps from multiple papers
* Support evidence-based explanations for identified gaps

---

## System Architecture

```text
Routers
   ↓
Services
   ↓
Agents
   ↓
Tools
   ↓
Database
```

### Responsibilities

#### Routers

Handle HTTP requests and responses.

#### Services

Contain business logic, validations, workflows, and database operations.

#### Agents

Perform reasoning and AI-based analysis.

#### Tools

Provide supporting functionality for evidence and gap generation.

#### Database

Stores projects, batches, papers, analyses, comparisons, and research gaps.

---

## Technology Stack

### Backend

* FastAPI
* SQLModel
* PostgreSQL
* Docker
* Agno
* Groq
* PyMuPDF

### Frontend

* HTML
* CSS
* Vanilla JavaScript
* Fetch API

### Database

* PostgreSQL 16

---

## Database Entities

### Projects

Stores research projects.

### Batches

Stores batches belonging to projects.

### Papers

Stores uploaded research papers.

### Paper Chunks

Stores extracted chunks from research papers.

### Paper Analyses

Stores AI-generated paper analysis results.

### Comparisons

Stores cross-paper comparison results.

### Research Gaps

Stores generated research gaps.

### Gap Paper Mappings

Maps research gaps to supporting papers.

---

## Installation

### Clone Repository

```bash
git clone https://github.com/ShreyaSusan/AI-Research-Paper-Analyzer.git
cd AI-Research-Paper-Analyzer
```

### Create Environment File

Create a `.env` file:

```env
DATABASE_URL=postgresql://postgres:postgres@localhost:5432/research_gap_db
GROQ_API_KEY=YOUR_API_KEY
```

### Start PostgreSQL

```bash
docker compose up -d
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run Application

```bash
uvicorn app.main:app --reload
```

---

## API Documentation

After starting the server:

```
http://localhost:8000/docs
```

---

## Current Workflow

```text
Project
   ↓
Batch
   ↓
Paper Upload
   ↓
PDF Extraction
   ↓
Paper Analysis
   ↓
Comparison
   ↓
Research Gap Generation
   ↓
Evidence-Based Explanation
```

---

## Future Enhancements

* Advanced section-based paper processing
* Improved gap evidence tracing
* Enhanced comparison workflows
* Interactive dashboard and visualizations
* Export research reports

---

## Author

Shreya Susan
