# Physics Lectures Platform

Physics Lectures Platform is a full-stack learning application for browsing lecture content, videos, resources, and enrollment progress. The codebase includes a TypeScript React frontend and a Python backend with API routes, services, and tests.

## Tech Stack

- React with TypeScript and Vite
- Python backend
- Docker and Docker Compose

## Repository Structure

- client/: frontend application for courses, videos, resources, and authentication flows
- server/: backend API, services, database layer, and test suite
- server/transcripts/: lecture transcript assets

## Getting Started

### Frontend

`ash
cd client
npm install
npm run dev
`

### Backend

`ash
cd server
pip install -r requirements.txt
uvicorn app.main:app --reload
`

## Environment

Use server/.env.example as the starting point for local configuration.

## Notes

This public repository keeps secrets out of version control. Store real values only in local .env files.
