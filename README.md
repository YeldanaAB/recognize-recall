# RecognizeRecall

**Don't just recognize the answer. Learn to recall it.**

RecognizeRecall is an AI-powered active-recall learning platform that transforms students' study materials into personalized practice exams, exercises, and feedback.

## The Problem

Students spend hours studying, rereading notes, watching tutorials, and reviewing examples. However, recognizing information while studying doesn't necessarily mean they can independently recall or apply it during an exam.

Traditional study tools often focus on flashcards and memorization rather than testing a student's ability to solve problems, explain concepts, and apply what they've learned.

Students also struggle to identify exactly why their answers are incorrect and which topics they need to improve.

## The Solution

RecognizeRecall turns virtually any study material into interactive, personalized practice.

Students can upload notes, PDFs, documents, code, and other learning materials. AI analyzes the content and generates practice questions with prepared answer keys.

Students can then test themselves, submit answers, receive detailed feedback, and practise their weak areas until they can confidently answer without assistance.

## Core Features

- **Study Material Uploads:** Upload PDFs, documents, notes, code, and other study resources.
- **AI Practice Generation:** Automatically generate personalized questions and exercises from uploaded materials.
- **Active Recall:** Test knowledge through independent problem-solving rather than passive rereading.
- **Intelligent Answer Evaluation:** Evaluate answers based on correctness and meaning, not just exact text matching.
- **Detailed Feedback:** Identify mistakes, explain why they are incorrect, and show possible corrections.
- **Multiple Feedback Modes:**
  - Highlight differences between the student's answer and the expected answer.
  - Reveal the correct answer.
  - Explain the student's specific mistakes step by step.
- **Adaptive Practice:** Identify weak topics and generate targeted exercises.
- **Progress Tracking:** Monitor performance, recurring mistakes, and improvement over time.
- **AI Provider Integration:** Support different AI providers and allow users to connect their own API keys.
- **AI API Directory:** Discover AI providers, free API tiers, documentation, pricing, and usage limits.

## Technology Stack

| Technology | Purpose |
|---|---|
| Next.js | Frontend framework and application routing |
| React | Interactive user interface |
| TypeScript | Type safety and maintainable code |
| Tailwind CSS | Styling and responsive design |
| Python | Backend development |
| FastAPI | Backend API and application logic |
| PostgreSQL | Database |
| SQLAlchemy | Database ORM |
| Monaco Editor | Interactive programming editor |
| OpenAI / Gemini / Groq / other providers | AI-powered question generation and evaluation |
| Docker | Isolated code execution |
| Vercel | Frontend deployment |
| Railway | Backend hosting |

*The stack and integrations are planned; components will be added as development progresses.*

## Project Structure

```text
recognize-recall/
│
├── frontend/                         # Next.js + React + TypeScript
│   ├── public/                       # Images, icons, static assets
│   │
│   ├── src/
│   │   ├── app/                      # Pages and routing
│   │   │   ├── page.tsx              # Homepage
│   │   │   ├── layout.tsx            # Root layout
│   │   │   ├── globals.css           # Global styles
│   │   │   ├── dashboard/            # Student dashboard
│   │   │   ├── study/                # Study sessions
│   │   │   ├── practice/             # Practice exercises
│   │   │   ├── progress/             # Progress tracking
│   │   │   └── settings/             # User settings
│   │   │
│   │   ├── components/               # Reusable UI components
│   │   │   ├── ui/
│   │   │   ├── dashboard/
│   │   │   ├── editor/
│   │   │   └── upload/
│   │   │
│   │   ├── hooks/                    # Custom React hooks
│   │   ├── lib/                      # Frontend utilities
│   │   └── types/                    # TypeScript types
│   │
│   ├── package.json
│   ├── tsconfig.json
│   └── ...
│
├── backend/                          # Python + FastAPI
│   ├── app/
│   │   ├── main.py                   # Backend entry point
│   │   ├── api/                      # API routes and endpoints
│   │   │   ├── routes/
│   │   │   └── dependencies.py
│   │   │
│   │   ├── core/                     # Configuration and security
│   │   ├── models/                   # Database models
│   │   ├── schemas/                  # Request/response schemas
│   │   ├── services/
│   │   │   ├── ai/                   # AI provider integrations
│   │   │   ├── generation/           # Question generation
│   │   │   └── evaluation/           # Answer evaluation
│   │   │
│   │   ├── database/                 # Database connection
│   │   └── utils/                    # Helper functions
│   │
│   ├── tests/                        # Backend tests
│   ├── requirements.txt
│   └── .env.example
│
├── docs/                             # Project documentation
│
├── .gitignore
└── README.md
```

*Note: This represents the planned project architecture. Directories and files will be added as development progresses.*

## How It Works

1. A student uploads their study material.
2. RecognizeRecall analyzes the content.
3. AI generates personalized practice questions and prepares answer keys.
4. The student independently completes the exercises.
5. RecognizeRecall evaluates the answers and provides feedback.
6. The platform identifies weak areas and generates additional targeted practice.

## Project Goals

The goal is to build a flexible learning platform that works across different subjects, including:

- Computer Science and Programming
- Mathematics
- Languages
- Literature and Essay Writing
- Science
- Other academic subjects

RecognizeRecall aims to help students move beyond recognizing information toward independently understanding, remembering, and applying it.

## Development Roadmap

- [ ] Initial Next.js project setup
- [ ] Design and implement dashboard
- [ ] User authentication
- [ ] Study material uploads
- [ ] AI question generation
- [ ] Interactive practice interface
- [ ] Answer evaluation and feedback
- [ ] AI provider integrations
- [ ] API provider directory
- [ ] Progress tracking and analytics
- [ ] Adaptive practice and mock exams
- [ ] Deployment

## Project Status

🚧 **In Development**

RecognizeRecall is currently in its early development stage. Features and technologies are subject to change as the platform evolves.
