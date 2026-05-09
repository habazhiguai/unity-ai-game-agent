# Unity AI Game Development Agent MVP

An autonomous AI-powered Unity game development workflow using multi-agent orchestration.

## Features

- AI task planning
- Auto C# generation
- Unity Editor integration
- Prefab generation
- PlayMode test automation

## Setup

### Backend

```bash
cd backend
pip install -r requirements.txt
uvicorn main:app --reload
```

### Unity

1. Open unity folder in Unity Hub
2. Run backend server
3. Unity Menu:
   AI Agent → Import Generated Scripts

## API Example

```bash
curl -X POST http://127.0.0.1:8000/generate \
-H "Content-Type: application/json" \
-d '{"prompt":"Create a third person RPG demo with enemy AI"}'
```
