# Hospital Transfer Helper

A small practice project built on the OpenAI Agents SDK. It's my take on the
"agents-as-tools" pattern from week 2 of the course (`course_content/2_openai`),
reworked from cold sales emails into a hospital transfer problem.

Three hospitals (STAR Central, South, and North) each run as their own agent.
When a patient needs a transfer, a coordinator agent asks the hospitals whether
they can help, weighs travel and waiting times, and recommends one.

It only suggests a destination — it doesn't move patients or give medical
advice. The hospital data is made up.

## What I borrowed from the course

The labs in `2_openai` build a sales-email system; the techniques carry over
directly:

- **Agents as tools** (lab 2): each hospital agent is exposed to the
  coordinator via `.as_tool()`, the same way the three email writers fed the
  Sales Manager.
- **`@function_tool`** (lab 2): `get_travel_time` / `get_waiting_time` are plain
  functions wrapped with the decorator.
- **Structured outputs** (lab 3): the coordinator returns a Pydantic
  `Recommendation` via `output_type` instead of free text.
- **Tracing** (throughout): each run opens a `trace(...)` and prints the
  trace URL.

## Run it

Copy `.env.sample` to `.env` and add your OpenAI key, then:

```
uv run server.py
```

and open http://localhost:8000.

To try it from the console instead:

```
uv run coordinator.py
```

## Files

- `hospital_data.py` — hospital descriptions, travel/waiting times, and the lookup tools
- `coordinator.py` — the hospital agents and the coordinator that picks a destination
- `server.py` — a small stdlib HTTP server
- `index.html` — the web UI
