# FrontEnd Text Summarization

## Project Description
This is a Vue 3 application with a dark theme. The app displays a history of text summaries on the left sidebar as tabs. Each tab represents a previous summary fetched from a backend API. Clicking a tab loads and displays the original text alongside its summary in the main content area.

Features:
- Left sidebar with vertical tabs showing summary history (title and preview)
- Dynamic fetching of summaries and detailed summary text from backend APIs
- PDF Generation user can generate PDF of text after summarize data
- Responsive layout with scrollable content areas
- Accessibility considerations with keyboard navigation support
- Error handling and loading indicators for API requests
---


## Prerequisites
- Node.js (version 16 or newer recommended)
- npm (comes with Node.js)
- Access to a backend API that exposes the following endpoints:

---

## Installation
1. Clone or download this repository
2. Navigate into the project directory
3. Install dependencies:
    npm install
4. Set up environment variables:
- Copy `.env.example` to `.env`
- Edit `.env` to set `VITE_API_BASE_URL` to your backend API base URL, e.g.:
      VITE_API_BASE_URL=https://api.yourservice.com

---

## Running the Application

### Development Server
Start the Vite development server with hot module replacement:
    npm run dev

Open your browser and navigate to the URL shown in console (usually http://localhost:5173).
### Production Build
To build a production-ready bundle:
    npm run build
To preview the production build locally:
    npm run preview

---
