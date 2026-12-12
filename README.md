# AI Job Interview Simulator — local project

A chat-based practice simulator for AI in Accounting. Open this folder in the ChatGPT desktop app in Codex mode, using a local project (not a cloud task/worktree). The files are local; the model may be hosted remotely. No separate Gemini API key is required when using Codex with your ChatGPT account, subject to account access and usage limits.

## Windows setup

1. Extract the ZIP. Install Python 3 if it is not already installed (https://www.python.org/downloads/).
2. Double-click `download_transcripts.bat`. It creates a private virtual environment and attempts to fetch the 25 assigned YouTube caption files. No API key is required by the caption utility. The download can fail when captions are absent or requests are blocked.
3. Review `knowledge/transcripts/status.json`. Save authorized missing captions manually from YouTube Show transcript as `NN.txt`, using the corresponding ID in `knowledge/sources.json`. The source index maps the Anthropic Academy material to `knowledge/transcripts/02.md` and records its partial coverage. Verify captions against the original videos. Use `knowledge/topic_guide.md` as a provisional fallback.
4. Install the ChatGPT desktop app from https://chatgpt.com/download/ and sign in. Select Codex, open this folder as a local project, and start a chat. Keep `.agents` in the folder.
5. Before practising, ask: `Check whether you can read AGENTS.md, .agents/skills/ai-interview/SKILL.md and the course materials. List missing or empty sources by ID. Do not start the interview.`
6. Once the source files are ready, start a new chat in the same project and type `Start an interview.` Set a five-minute timer if desired, and type `finish interview` to conclude. The skill aims for approximately five questions, one per turn, with feedback only at the end.
7. Ask Codex to save the complete real interview and feedback to `transcripts/local_interview.md`. Verify the wording and completeness against the chat.

## GitHub and submission

Use GitHub Desktop or Git to publish the project as a separate repository. Make sure your teacher can access it. The `.gitignore` intentionally excludes downloaded course content, personal transcripts, virtual environments and secrets. Keep course content local unless you have permission to redistribute it. The repository contains source links and setup instructions so others can obtain authorized materials. Submit the real interview transcript separately as required by the teacher.

## Current limitations

The local Anthropic Academy file provides learning objectives and available course excerpts. Full lesson transcripts and readings are outside its coverage. The simulator uses those excerpts alongside the video captions, whose accuracy should be checked against the original videos.
