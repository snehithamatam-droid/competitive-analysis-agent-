# competitive-analysis-agent-
# AI-Powered Competitive Analysis Agent

## Project Overview
An AI-powered agent that helps businesses identify competitors, compare their performance, find market gaps, and generate actionable recommendations.

## Technology Stack
- Backend: Node.js, Express.js
- Database: Supabase
- Workflow Automation: n8n
- API Testing: Postman
- Version Control: Git and GitHub

## Backend Implementation
- Business CRUD APIs
- Competitor creation and retrieval APIs
- Analysis creation and result update APIs
- Supabase database integration
- n8n webhook integration to trigger analysis workflows

## Backend Setup
1. Open the backend folder.
2. Run `npm install`.
3. Create a `.env` file with the required Supabase and n8n configuration.
4. Run `node server.js`.

## Server
`http://localhost:5000`

## Project Structure
- `backend/` – Express backend
- `database/` – Database schema
- `n8n/` – Exported automation workflows
- `postman/` – API collection

## Current Progress
Backend APIs, Supabase integration, and initial n8n webhook connection have been implemented and tested.

**Note:** The complete AI research and analysis workflow is still under development.