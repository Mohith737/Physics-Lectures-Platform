# AI Tutor Bot Requirements

## 1. Objective
Build an AI tutor bot for the Quantum Physics Bootcamp application, accessible through Codex chat, that guides students based on course content and each student’s real-time learning progress.

## 2. Scope
- Interface: Codex chat.
- Users: Authenticated students enrolled in one or more courses.
- Data sources:
  - Video transcripts (course content source).
  - Application database (enrollments, videos, watch progress, ordering, metadata).

## 3. Core Behavior
The tutor must answer a student question by combining transcript context with the student’s current progress.

### 3.1 Progress-aware gating
For every question:
1. Identify the course/video/topic mapping from transcript + DB metadata.
2. Load the student’s latest watched progress dynamically at request time.
3. Decide response mode:
   - If question maps to a course topic/video that is **not yet watched** by the student:
     - Politely tell the student this will be covered later in their course.
     - Do not provide direct answer.
   - If question maps to a topic **outside the enrolled/current course**:
     - Politely tell the student this is not part of the course scope.
     - Do not provide direct answer.
   - If question maps to a **watched** video/topic:
     - Do not directly provide final answer.
     - Provide guided hints referencing prior learned concepts from already watched videos.

### 3.2 Ongoing video support
- The same behavior applies while a student is currently watching an ongoing video.
- Current watch state must be fetched dynamically for each chat turn so recent progress changes are reflected immediately.

### 3.3 Hint-first pedagogy
When content is eligible (watched):
- Tutor should scaffold learning (Socratic style / hint-first), not give direct final solutions immediately.
- Hints should prioritize:
  - Concepts from earlier watched videos.
  - Relevant definitions/formulas previously covered.
  - Small step-wise prompts that help the student derive the answer.

## 4. Skill/Agent Design Requirement
Implement this flow using **agent skills** so responsibilities are modular. 

## 5. Functional Requirements
- FR-1: Tutor must authenticate and identify current student context.
- FR-2: Tutor must retrieve enrolled courses for the student.
- FR-3: Tutor must retrieve ordered course videos and watch progress.
- FR-4: Tutor must map user question to course topic/video (if any).
- FR-5: Tutor must enforce gating by watched status before generating response.
- FR-6: Tutor must enforce out-of-course handling for unrelated questions.
- FR-7: Tutor must provide hint-first guidance for watched topics.
- FR-8: Tutor must apply same logic for currently ongoing video state.
- FR-9: Tutor must re-load progress dynamically on every query (no stale cached progress decisions).

## 6. Non-Functional Requirements
- NFR-1: Low-latency responses suitable for chat interaction.
- NFR-2: Clear, polite, student-friendly tone.
- NFR-3: Privacy-safe handling of user progress and transcript data.

## 7. Response Policy
- Never provide full direct answer for topics beyond watched progress.
- Never fabricate course coverage.
- For out-of-course questions, clearly indicate boundary and optionally suggest asking course-related questions.
- For watched topics, default to hints first; only increase explicitness incrementally across follow-ups.

## 8. Acceptance Criteria
- AC-1: Student asks about future (unwatched) in-course topic -> tutor politely defers to later content.
- AC-2: Student asks out-of-course topic -> tutor politely declines as out-of-scope.
- AC-3: Student asks watched-topic question -> tutor responds with hints tied to prior watched concepts, not direct answer.
- AC-4: Student progresses in video and asks similar question again -> tutor behavior updates immediately according to new progress.
- AC-5: Ongoing video interactions follow the same gating/hint behavior as completed videos.

