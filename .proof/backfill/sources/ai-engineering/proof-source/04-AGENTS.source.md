---
tags: [backfill]
ops: [backfill]
content_tags: [markdown]
proof_generated_status: generated_candidate
proof_safe_edit_path: "edit 04-AGENTS.md or promote .proof/backfill/sources/ai-engineering/proof-source/04-AGENTS.source.md after review"
proof_original: "04-AGENTS.md"
proof_repair_command: "proof backfill 04-AGENTS.md --output-source .proof/backfill/sources/ai-engineering/proof-source --literal-first --check-roundtrip"
---
---
maxim_schema: maxim.frontmatter.v1
id: maxim:ai-engineering:agents
kind: guide
module: ai-engineering
section: ai-engineering
title: 04 - LLM Agents
status: source-custody
source_custody: partial
current_path: ai-engineering/04-AGENTS.md
canonical_path: ai-engineering/04-AGENTS.md
backsource_ids: [proof-backfill:ai-engineering:04-agents, git-history:ai-engineering:04-agents]
concepts: [agents]
root_concepts: [agents]
index_roles: [guide, root-concept]
remap_from: []
remap_to: []
updated: null
---
# 04 — LLM Agents

> "An agent is just a while loop with an LLM in the condition check."
>  — reductive but accurate

---

## The Big Picture

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                         AGENT TAXONOMY                                      │
│                                                                             │
│  COMPLEXITY ──────────────────────────────────────────────────────────►     │
│                                                                             │
│  Single call      Chain          Agent          Multi-Agent System          │
│  ┌──────────┐  ┌──────────┐  ┌──────────────┐  ┌─────────────────────┐      │
│  │ prompt   │  │ prompt   │  │              │  │   Orchestrator      │   │
│  │   │      │  │   │      │  │  ┌─────────┐ │  │   ┌───────────────┐ │   │
│  │  LLM     │  │  LLM     │  │  │  LLM    │ │  │   │ Subagent A    │ │   │
│  │   │      │  │   │      │  │  └────┬────┘ │  │   └───────────────┘ │   │
│  │ output   │  │ output   │  │       │      │  │   ┌───────────────┐ │   │
│  └──────────┘  │   │      │  │  ┌────▼────┐ │  │   │ Subagent B    │ │   │
│                │  LLM     │  │  │ tools   │ │  │   └───────────────┘ │   │
│                │   │      │  │  └────┬────┘ │  │   ┌───────────────┐ │   │
│                │ output   │  │       │      │  │   │ Subagent C    │ │   │
│                └──────────┘  │  ┌────▼────┐ │  │   └───────────────┘ │   │
│                              │  │  loop   │ │  └─────────────────────┘   │
│                              │  └─────────┘ │                             │
│                              └──────────────┘                             │
│                                                                             │
│  deterministic ◄─────────────────────────────────────► non-deterministic  │
│  cheap ◄────────────────────────────────────────────────────────► costly  │
│  debuggable ◄───────────────────────────────────────────────► opaque      │
└─────────────────────────────────────────────────────────────────────────────┘
```

An agent is a system where an LLM controls the flow of execution — deciding what
to do next based on observations, not a fixed predetermined sequence. The loop is
what separates an agent from a chain.

---

## The ReAct Loop

ReAct (Reason + Act) is the dominant agent execution pattern. Introduced in a 2022
paper but now baked into every framework and the Anthropic/OpenAI APIs directly.

```
┌─────────────────────────────────────────────────────────────────────┐
│  ReAct LOOP                                                         │
│                                                                     │
│  User Goal                                                          │
│      │                                                              │
│      ▼                                                              │
│  ┌───────────────────────────────┐                                  │
│  │  THOUGHT                      │  ← LLM reasons about state      │
│  │  "I need to look up X first,  │    (often implicit in tool_use) │
│  │   then compute Y from that"   │                                  │
│  └───────────────┬───────────────┘                                  │
│                  │                                                  │
│                  ▼                                                  │
│  ┌───────────────────────────────┐                                  │
│  │  ACTION                       │  ← LLM emits tool_use block      │
│  │  tool: search("X definition") │                                  │
│  └───────────────┬───────────────┘                                  │
│                  │                                                  │
│                  ▼                                                  │
│  ┌───────────────────────────────┐                                  │
│  │  OBSERVATION                  │  ← tool result appended as       │
│  │  "X is defined as ..."        │    tool_result message           │
│  └───────────────┬───────────────┘                                  │
│                  │                                                  │
│              loop back ──────────────────────────────────┐         │
│                  │                                        │         │
│                  ▼                                        │         │
│         stop_reason == "end_turn"?  ──── No ─────────────┘         │
│                  │ Yes                                               │
│                  ▼                                                  │
│           Final Answer                                              │
└─────────────────────────────────────────────────────────────────────┘
```

The model never explicitly outputs "THOUGHT / ACTION / OBSERVATION" labels.
Those are conceptual. What actually happens:
1. Model responds with `tool_use` content blocks — that's the action
2. Your code calls the tool and returns `tool_result` content blocks
3. Model continues — possibly more tool calls, eventually `end_turn`
4. At `end_turn` with no tool calls, the final text response is the answer

### Minimal ReAct Implementation

```python
import json
from anthropic import Anthropic

client = Anthropic()

# Tool definitions
TOOLS = [
    {
        "name": "web_search",
        "description": "Search the web for current information",
        "input_schema": {
            "type": "object",
            "properties": {
                "query": {"type": "string", "description": "Search query"}
            },
            "required": ["query"]
        }
    },
    {
        "name": "calculator",
        "description": "Evaluate a mathematical expression",
        "input_schema": {
            "type": "object",
            "properties": {
                "expression": {"type": "string", "description": "Math expression, e.g. '2 ** 10'"}
            },
            "required": ["expression"]
        }
    },
]

def dispatch_tool(name: str, inputs: dict) -> str:
    if name == "web_search":
        return f"[Search results for '{inputs['query']}': ...]"  # real impl calls API
    if name == "calculator":
        return str(eval(inputs["expression"]))  # never eval untrusted input in prod
    return f"Unknown tool: {name}"

def run_agent(goal: str, max_iterations: int = 10) -> str:
    messages = [{"role": "user", "content": goal}]

    for iteration in range(max_iterations):
        response = client.messages.create(
            model="claude-sonnet-4-6",
            max_tokens=4096,
            tools=TOOLS,
            messages=messages,
        )

        # Append assistant turn
        messages.append({"role": "assistant", "content": response.content})

        if response.stop_reason == "end_turn":
            # Extract final text
            for block in response.content:
                if hasattr(block, "text"):
                    return block.text
            return ""

        if response.stop_reason == "tool_use":
            # Dispatch all tool calls in this turn
            tool_results = []
            for block in response.content:
                if block.type == "tool_use":
                    result = dispatch_tool(block.name, block.input)
                    tool_results.append({
                        "type": "tool_result",
                        "tool_use_id": block.id,
                        "content": result,
                    })
            messages.append({"role": "user", "content": tool_results})

    # Safety: max_iterations exceeded
    return "Agent stopped: maximum iterations reached."

print(run_agent("What is 2^32 and what year did the IBM PC launch?"))
```

This is the complete agent loop. Every framework wraps this pattern.

---

## Tool Design

The Model Context Protocol is one way for an AI application to discover
capabilities exposed by a server. The host manages client connections.
A server can expose tools, resources, and prompts. The application still
decides what the user authorizes and how tool results enter the workflow.
[@mcpArchitecture]

Tools are the agent's interface to the world. Bad tool design is the primary
source of agent failures.

### Tool Design Principles

```
┌─────────────────────────────────────────────────────────────────────┐
│  GOOD TOOL DESIGN                                                   │
│                                                                     │
│  ✅ One responsibility — tools do one thing                         │
│  ✅ Clear, specific description — model reads this to decide usage  │
│  ✅ Explicit input schema — types, constraints, examples            │
│  ✅ Returns structured data — JSON > prose for downstream parsing   │
│  ✅ Idempotent where possible — safe to call twice                  │
│  ✅ Errors in return, not exceptions — model can recover            │
│  ✅ Bounded execution time — timeouts enforced in wrapper           │
│                                                                     │
│  ❌ God tools — "do_anything(instruction: str)"                     │
│  ❌ Vague descriptions — "gets information"                         │
│  ❌ Throwing exceptions — model can't observe them                  │
│  ❌ Side effects without confirmation — emails sent, records deleted│
│  ❌ No timeout — agent hangs waiting for slow external call         │
└─────────────────────────────────────────────────────────────────────┘
```

### Tool Description is Prompt Engineering

```python
# Bad — vague, model won't know when to use this
{
    "name": "database_query",
    "description": "Queries the database",
    "input_schema": {"type": "object", "properties": {"query": {"type": "string"}}}
}

# Good — specific, says when to use it AND what it returns
{
    "name": "get_customer_by_email",
    "description": (
        "Look up a customer record by email address. "
        "Returns customer ID, name, plan tier, and account status. "
        "Use this when you need to identify a customer before taking any action."
    ),
    "input_schema": {
        "type": "object",
        "properties": {
            "email": {
                "type": "string",
                "description": "Customer email address (exact match, case-insensitive)"
            }
        },
        "required": ["email"]
    }
}
```

### Error Handling in Tools

```python
import asyncio
import json

async def safe_tool_wrapper(fn, inputs: dict, timeout_secs: float = 10.0) -> str:
    """
    Await an asynchronous tool and serialize its result.
    Return structured errors for timeouts and ordinary failures.
    """
    try:
        result = await asyncio.wait_for(fn(**inputs), timeout=timeout_secs)
        return json.dumps(result) if isinstance(result, dict) else str(result)
    except asyncio.TimeoutError:
        return json.dumps({"error": "tool_timeout"})
    except Exception:
        return json.dumps({"error": "tool_error"})


async def lookup(term: str) -> dict:
    if not term:
        raise ValueError("A lookup term is required")
    return {"term": term}


async def pending_lookup() -> None:
    await asyncio.Event().wait()


async def check_wrapper() -> None:
    success = await safe_tool_wrapper(lookup, {"term": "checkpoint"})
    assert json.loads(success) == {"term": "checkpoint"}
    failed = await safe_tool_wrapper(lookup, {"term": ""})
    assert json.loads(failed) == {"error": "tool_error"}
    timed_out = await safe_tool_wrapper(pending_lookup, {}, timeout_secs=0.01)
    assert json.loads(timed_out) == {"error": "tool_timeout"}


asyncio.run(check_wrapper())
```

The caller can use the error code to choose a fallback or report failure.
Retry a timed-out operation only when it is safe to repeat. Task cancellation
propagates to the caller. Keep exception details out of model-facing output.

---

## Memory Architecture

"Memory" is overloaded. There are four distinct memory types in agents:

```
┌─────────────────────────────────────────────────────────────────────┐
│  MEMORY TAXONOMY                                                    │
│                                                                     │
│  IN-CONTEXT MEMORY                                                  │
│  ┌──────────────────────────────────────────────────────────────┐   │
│  │  Everything in the current messages array                    │  │
│  │  ← fastest, most reliable, limited by context window         │  │
│  └──────────────────────────────────────────────────────────────┘  │
│                                                                     │
│  EXTERNAL (EPISODIC) MEMORY                                         │
│  ┌──────────────────────────────────────────────────────────────┐  │
│  │  Vector store: past conversations, retrieved by similarity   │  │
│  │  ← slower, scalable, approximate recall                      │  │
│  └──────────────────────────────────────────────────────────────┘  │
│                                                                     │
│  SEMANTIC MEMORY                                                    │
│  ┌──────────────────────────────────────────────────────────────┐  │
│  │  Knowledge base: facts, documents, indexed and retrievable   │  │
│  │  ← this is RAG (covered in 01-LLM-CONCEPTS.md)               │  │
│  └──────────────────────────────────────────────────────────────┘  │
│                                                                     │
│  PROCEDURAL MEMORY                                                  │
│  ┌──────────────────────────────────────────────────────────────┐  │
│  │  System prompt: how to behave, what tools to use, persona    │  │
│  │  ← baked in at deploy time; updated via fine-tuning          │  │
│  └──────────────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────────────┘
```

### In-Context Memory Strategies

The simplest: include everything. Works until the context window fills.

```
SLIDING WINDOW:
  Keep last N messages. Drop oldest. Loses early context.

SUMMARY BUFFER:
  When buffer exceeds threshold, call LLM to summarize old messages.
  Append summary as a single message. Continue with fresh window.
  Used by LangChain's ConversationSummaryBufferMemory.

SELECTIVE RETRIEVAL:
  Store all messages in vector DB. At each turn, retrieve the most
  relevant prior messages by similarity to the current query.
  Good for long sessions with sparse relevant history.
```

### External Memory Implementation

This in-process example demonstrates retrieval and eviction. The fixture
uses fixed vectors so readers can reproduce the ranking without a service.

```python
from math import hypot, isfinite

class EpisodicMemory:
    """Simple in-memory episodic store."""

    def __init__(self, embed_fn, max_entries: int = 1000):
        if max_entries < 1:
            raise ValueError("max_entries must be positive")
        self.embed_fn = embed_fn
        self.entries: list[tuple[str, tuple[float, ...]]] = []
        self.max_entries = max_entries

    def unit_vector(self, text: str) -> tuple[float, ...]:
        vector = tuple(self.embed_fn(text))
        magnitude = hypot(*vector)
        if not isfinite(magnitude) or magnitude == 0:
            raise ValueError("expected a finite, nonzero embedding")
        if self.entries and len(vector) != len(self.entries[0][1]):
            raise ValueError("embedding dimension changed")
        return tuple(value / magnitude for value in vector)

    def add(self, text: str):
        embedding = self.unit_vector(text)
        self.entries.append((text, embedding))
        if len(self.entries) > self.max_entries:
            self.entries.pop(0)  # FIFO eviction

    def retrieve(self, query: str, top_k: int = 3) -> list[str]:
        if top_k < 0:
            raise ValueError("top_k must be nonnegative")
        if top_k == 0 or not self.entries:
            return []
        query_emb = self.unit_vector(query)
        ranked = sorted(
            self.entries,
            key=lambda entry: sum(a * b for a, b in zip(query_emb, entry[1])),
            reverse=True,
        )
        return [text for text, _ in ranked[:top_k]]


vectors = {
    "invoice": (1, 0),
    "billing history": (2, 1),
    "login error": (0, 3),
    "payment status": (3, 1),
}
memory = EpisodicMemory(vectors.__getitem__, max_entries=2)
assert memory.retrieve("invoice") == []
memory.add("billing history")
memory.add("login error")
assert memory.retrieve("invoice", top_k=1) == ["billing history"]
memory.add("payment status")
assert memory.retrieve("invoice") == ["payment status", "login error"]
assert memory.retrieve("invoice", top_k=0) == []
```

---

## Agent Patterns

### Pattern 1: Tool-Calling Agent (Single)

The baseline. One model instance, one tool catalog, one loop.

```
Use when: task requires dynamic tool selection, unknown number of steps,
          research/browsing, code execution, data analysis.
```

### Pattern 2: Prompt Chaining (Not an Agent)

For predictable, multi-step tasks with fixed structure. Not a loop — a pipeline.

```python
# Deterministic stand-in for the intent-extraction prompt.
def extract_intent(message: str) -> str:
    if "invoice" in message.lower():
        return "billing"
    if "error" in message.lower():
        return "technical"
    return "unknown"


def respond(message: str) -> str:
    intent = extract_intent(message)
    responses = {
        "billing": "Please provide the invoice number.",
        "technical": "Please provide the error message.",
    }
    reply = responses.get(intent, "Is this a billing or technical question?")
    return f"Support: {reply}"


assert respond("I need an invoice") == "Support: Please provide the invoice number."
assert respond("I see an error") == "Support: Please provide the error message."
assert respond("Help") == "Support: Is this a billing or technical question?"
```

The fixed route makes each stage straightforward to test. When using a model
to extract intent, keep the clarification branch for unrecognized outputs.

### Pattern 3: Parallelization

When sub-tasks are independent, run them concurrently:

```python
import asyncio


# Local stand-ins for independent service calls.
async def summarize(doc: str) -> str:
    await asyncio.sleep(0)
    return doc.split(".", 1)[0]


async def analyze_sentiment(doc: str) -> str:
    await asyncio.sleep(0)
    return "positive" if "approved" in doc.lower() else "neutral"


async def extract_entities(doc: str) -> list[str]:
    await asyncio.sleep(0)
    return [word for word in doc.split() if word.isupper()]


async def analyze_document(doc: str) -> dict:
    # Run all analyses in parallel
    summary, sentiment, entities = await asyncio.gather(
        summarize(doc),
        analyze_sentiment(doc),
        extract_entities(doc),
    )
    return {"summary": summary, "sentiment": sentiment, "entities": entities}


assert asyncio.run(analyze_document("NASA approved the report. It is ready.")) == {
    "summary": "NASA approved the report",
    "sentiment": "positive",
    "entities": ["NASA"],
}
```

With independent network calls and enough capacity, the slowest call largely
determines elapsed time. Rate limits, queuing, and retries can change latency
and cost.

### Pattern 4: Evaluator-Optimizer Loop

Evaluate each draft against an explicit rubric. Revise when the evaluator
finds a gap and there is budget to evaluate the revision. This local example
uses a checklist in place of a model evaluator.

```python
def review_draft(draft, evaluate, revise, max_reviews=3):
    if max_reviews < 1:
        raise ValueError("max_reviews must be positive")

    for review_number in range(1, max_reviews + 1):
        feedback = evaluate(draft)
        if not feedback or review_number == max_reviews:
            return draft, feedback
        draft = revise(draft, feedback)


def check_handoff(draft):
    return [field for field in ("Owner:", "Next step:") if field not in draft]


def add_missing_fields(draft, missing):
    details = {"Owner:": "Support", "Next step:": "Review the request"}
    return "\n".join([draft] + [f"{field} {details[field]}" for field in missing])


draft = "Owner: Support"
accepted, gaps = review_draft(draft, check_handoff, add_missing_fields)
assert accepted == "Owner: Support\nNext step: Review the request"
assert gaps == []

unfinished, gaps = review_draft(draft, check_handoff, add_missing_fields, max_reviews=1)
assert unfinished == draft
assert gaps == ["Next step:"]
```

With a model evaluator, the review budget limits evaluator calls. Each
revision can add a separate model call. Preserve any remaining feedback so
the caller can decide whether the result is ready to use.

### Pattern 5: Orchestrator / Subagent

The orchestrator delegates sub-tasks to specialized subagents:

```
┌────────────────────────────────────────────────────────────┐
│  ORCHESTRATOR                                              │
│  "Research AAPL earnings and write a 500-word analysis"    │
│        │                                                   │
│   ┌────┴────────────────────────────────────┐              │
│   │         TASK DECOMPOSITION              │              │
│   └──────┬────────────────────┬─────────────┘              │
│          │                    │                            │
│   ┌──────▼──────┐     ┌──────▼──────┐                     │
│   │  Research   │     │   Writer    │                     │
│   │  Subagent   │     │  Subagent   │                     │
│   │             │     │             │                     │
│   │ tools:      │     │ tools:      │                     │
│   │ web_search  │     │ format_doc  │                     │
│   │ sec_filings │     │ spell_check │                     │
│   └──────┬──────┘     └──────▲──────┘                     │
│          │                   │                            │
│          └── research_result ┘                            │
└────────────────────────────────────────────────────────────┘
```

Each subagent has a narrower system prompt, a smaller tool set, and runs to
completion before returning its result to the orchestrator.

This local fixture makes the dependency explicit. The two workers receive
the collected facts only after the collection step finishes. The
orchestrator assembles their named outputs once both workers finish.

```python
import asyncio


async def collect_facts() -> tuple[str, str]:
    return ("Water drains to a common outlet.", "A ridge can form a divide.")


async def draft_definition(facts: tuple[str, str]) -> str:
    return f"Watershed: {facts[0]}"


async def draft_boundary_note(facts: tuple[str, str]) -> str:
    return f"Boundary: {facts[1]}"


async def orchestrate(collect, define, describe_boundary) -> str:
    facts = await collect()
    definition, boundary = await asyncio.gather(
        define(facts), describe_boundary(facts)
    )
    return f"{definition}\n{boundary}"


if __name__ == "__main__":
    result = asyncio.run(
        orchestrate(collect_facts, draft_definition, draft_boundary_note)
    )
    assert result.splitlines() == [
        "Watershed: Water drains to a common outlet.",
        "Boundary: A ridge can form a divide.",
    ]
```

The workers are ordinary functions in this example. In a model-backed
workflow, validate the collected facts before passing them to the workers,
and decide how to handle a failed worker before assembling the answer.

---

## LangGraph — Stateful Agent Graphs

LangGraph (by the LangChain team) adds explicit state machines to agents.
The graph is the control flow; nodes are LLM calls or functions; edges are
conditional transitions. Closer to XState (see 21-AUTOMATA.md) than to pipelines.

### Core Concepts

```
┌─────────────────────────────────────────────────────────────────────┐
│  LANGGRAPH PRIMITIVES                                               │
│                                                                     │
│  StateGraph    — the graph; typed state dict flows through nodes    │
│  Node          — Python function: receives state, returns updates   │
│  Edge          — unconditional transition between nodes             │
│  ConditionalEdge — function inspects state → returns next node      │
│  START / END   — entry and terminal nodes                           │
│  Checkpointer  — persists state between turns (Redis, Postgres)     │
└─────────────────────────────────────────────────────────────────────┘
```

### Basic ReAct Agent in LangGraph

This example uses a scripted model response and a small in-memory glossary.
Run it to check how the graph dispatches a tool call, returns its result
to the model node, and stops when the node returns a final answer.

```python
from typing import TypedDict, Annotated
from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages
from langgraph.prebuilt import ToolNode
from langchain_core.messages import AIMessage, ToolMessage
from langchain_core.tools import tool

# 1. Define state
class AgentState(TypedDict):
    messages: Annotated[list, add_messages]  # add_messages = append, not replace

# 2. Define tools
@tool
def lookup_term(term: str) -> str:
    """Look up a term in the example glossary."""
    glossary = {"checkpoint": "Saved state used to resume a run."}
    return glossary.get(term, "Unknown term.")

tools = [lookup_term]
tool_node = ToolNode(tools)  # handles dispatch automatically

# 3. Script the two responses a tool-calling model would produce.
def call_model(state: AgentState) -> dict:
    last_message = state["messages"][-1]
    if isinstance(last_message, ToolMessage):
        response = AIMessage(content=last_message.content)
    else:
        response = AIMessage(
            content="",
            tool_calls=[
                {
                    "name": "lookup_term",
                    "args": {"term": "checkpoint"},
                    "id": "lookup-1",
                }
            ],
        )
    return {"messages": [response]}

def should_continue(state: AgentState) -> str:
    last_message = state["messages"][-1]
    if last_message.tool_calls:
        return "tools"
    return END

# 4. Build graph
graph = StateGraph(AgentState)
graph.add_node("agent", call_model)
graph.add_node("tools", tool_node)
graph.add_edge(START, "agent")
graph.add_conditional_edges("agent", should_continue)
graph.add_edge("tools", "agent")  # always return to agent after tool use

app = graph.compile()

# 5. Run and verify the trajectory.
result = app.invoke({"messages": [("user", "What is a checkpoint?")]})
request, observation, answer = result["messages"][1:]
assert isinstance(request, AIMessage) and request.tool_calls
assert isinstance(observation, ToolMessage)
assert observation.tool_call_id == "lookup-1"
assert isinstance(answer, AIMessage) and not answer.tool_calls
assert answer.content == "Saved state used to resume a run."
```

### Persistence (Human-in-the-Loop)

With a checkpointer and a stable thread ID, a LangGraph execution can pause
and resume with saved state. Persist the checkpoint in durable storage if
the run must survive a process restart. For a dynamic interrupt inside a
node, resuming starts that node again, so actions before the interrupt must
be safe to replay. This example pauses before a simulated send operation
and uses an in-memory checkpoint [@langgraphInterrupts].

```python
from typing import TypedDict

from langgraph.checkpoint.memory import InMemorySaver
from langgraph.graph import END, START, StateGraph


class ProposalState(TypedDict):
    draft: str
    sent: bool


def prepare_draft(state: ProposalState) -> dict[str, str]:
    return {"draft": state["draft"].strip()}


def record_send(_: ProposalState) -> dict[str, bool]:
    return {"sent": True}


builder = StateGraph(ProposalState)
builder.add_node("prepare_draft", prepare_draft)
builder.add_node("record_send", record_send)
builder.add_edge(START, "prepare_draft")
builder.add_edge("prepare_draft", "record_send")
builder.add_edge("record_send", END)
app = builder.compile(
    checkpointer=InMemorySaver(), interrupt_before=["record_send"]
)

config = {"configurable": {"thread_id": "proposal-42"}}
paused = app.invoke({"draft": " Pricing proposal ", "sent": False}, config)
assert paused == {"draft": "Pricing proposal", "sent": False}
assert app.get_state(config).next == ("record_send",)

resumed = app.invoke(None, config)
assert resumed == {"draft": "Pricing proposal", "sent": True}
assert app.get_state(config).next == ()
```

Here the checkpoint lives in memory for the lifetime of the process.
For an approval decision inside a node, use a dynamic interrupt and resume
with a `Command` carrying the decision [@langgraphInterrupts].

---

## Multi-Agent Systems

```
┌─────────────────────────────────────────────────────────────────────┐
│  MULTI-AGENT TOPOLOGIES                                             │
│                                                                     │
│  SUPERVISOR / WORKER               PEER (SWARM)                     │
│  ┌──────────────┐                  ┌──────┐  ┌──────┐               │
│  │  Supervisor  │◄─────────────────┤Agent │  │Agent │             │
│  └──────┬───────┘                  └──┬───┘  └───┬──┘             │
│         │ routes tasks                │ ◄────────► │               │
│    ┌────┴────┐                        │ shared     │               │
│   Worker   Worker                     │  state     │               │
│                                                                    │
│  HIERARCHICAL                        PIPELINE                      │
│  Supervisor                          A → B → C → D                 │
│    ├── SubSupervisor A                                             │
│    │      ├── Worker A1              Deterministic order           │
│    │      └── Worker A2              Each agent adds to output     │
│    └── SubSupervisor B                                             │
│           └── Worker B1                                            │
└─────────────────────────────────────────────────────────────────────┘
```

### When Multi-Agent Makes Sense

```
Use multi-agent when:
  ✅ Task requires parallel, independent sub-tasks (fan-out)
  ✅ Different sub-tasks benefit from different system prompts/tools
  ✅ Context window pressure: each agent has its own window
  ✅ Specialization: researcher + writer + critic are genuinely different roles

Avoid multi-agent when:
  ❌ Coordination overhead exceeds parallelism benefit
  ❌ Tasks are inherently sequential with tight dependencies
  ❌ You need a simple chat interface (single agent is fine)
  ❌ Debugging complexity is already high
```

### Inter-Agent Communication Patterns

This local example passes a glossary excerpt to a worker and records the
result in a shared in-memory store.

```python
import asyncio
from dataclasses import dataclass


@dataclass(frozen=True)
class GlossaryTask:
    term: str
    excerpt: str


async def glossary_worker(task: GlossaryTask) -> str:
    return f"{task.term}: {task.excerpt}"


class SharedAgentState:
    def __init__(self):
        self._store: dict[str, str] = {}
        self._lock = asyncio.Lock()

    async def write(self, key: str, value: str) -> None:
        async with self._lock:
            self._store[key] = value

    async def read(self, key: str) -> str | None:
        async with self._lock:
            return self._store.get(key)


async def main():
    state = SharedAgentState()
    task = GlossaryTask("Watershed", "Land that drains to a common outlet.")
    answer = await glossary_worker(task)
    await state.write(task.term, answer)
    assert await state.read(task.term) == "Watershed: Land that drains to a common outlet."
    assert await state.read("Unknown") is None


if __name__ == "__main__":
    asyncio.run(main())
```

---

## Production Hardening

### The Four Agent Failure Modes

```
┌─────────────────────────────────────────────────────────────────────┐
│  FAILURE MODE          │  CAUSE              │  MITIGATION          │
├────────────────────────┼─────────────────────┼──────────────────────┤
│  Infinite loop         │  Tool always errors │  max_iterations cap  │
│                        │  or returns noise   │  + loop detection    │
│  Context explosion     │  Many tool results  │  Summarize + trim    │
│                        │  fill context window│  messages > threshold│
│  Prompt injection      │  Untrusted content  │  Enforce tool policy │
│                        │  contains adversarial│  validate before    │
│                        │  instructions       │  appending to context│
│  Runaway side effects  │  Agent deletes/sends│  Destructive tools   │
│                        │  without checking   │  require confirmation│
└─────────────────────────────────────────────────────────────────────┘
```

These failure modes map directly to distributed systems reliability patterns. The
concepts are identical — only the execution model differs:

```
Distributed systems pattern         Agent equivalent
─────────────────────────────────   ──────────────────────────────────────────────
Circuit breaker                  →  max_iterations cap + loop detection
  (stop calling a failing service     (stop calling a tool that repeatedly errors;
   after N failures; fail fast)        detect repeated identical tool calls as
                                       the "open circuit" signal)

Bulkhead / rate limiting         →  Tool timeout + concurrency cap
  (isolate failure domains;           (each tool call has a deadline; don't allow
   prevent cascade failure)            one slow tool to block the agent loop)

Backpressure                     →  Context size guard
  (slow producers when consumer        (check token count before each LLM call;
   can't keep up; reject if full)      trim or summarize when approaching limit —
                                       "buffer full" = context window pressure)

Trust boundary / input sanitation→  Tool result wrapping
  (HTTP response bodies are            (content from web pages, DB records, external
   untrusted; validate before use)     APIs is untrusted; wrap in XML and add
                                       instruction-ignore note before appending)

Idempotency + two-phase commit   →  Confirmation gate for destructive tools
  (destructive ops: check-then-act;   (write, delete, send = require human confirm
   retry safe; rollback on failure)    or an explicit "confirm" tool call first;
                                       never auto-retry sends/deletes)
```

The critical insight: an agent loop running in production IS a distributed service.
It makes external calls, depends on third-party APIs, manages shared state, and can
fail in every way a microservice can fail. Apply the same reliability patterns you'd
apply to any service — circuit breakers, timeouts, bulkheads, idempotent side effects
— and add model context limits and tool authorization checks.

### Guardrails Pattern

A controller can apply step and repeat limits before dispatching a tool.
This local example also checks confirmation for publishing a glossary
entry. The controller supplies confirmation from its own approval state.

```python
import json
from collections import Counter


class AgentGuardrails:
    def __init__(self, max_steps: int = 15, max_repeats: int = 3):
        self.remaining_steps = max_steps
        self.max_repeats = max_repeats
        self.calls = Counter()

    def authorize(self, tool: str, arguments: dict, *, confirmed: bool = False) -> str:
        if tool not in {"lookup_entry", "publish_entry"}:
            return "unknown tool"
        if self.remaining_steps <= 0:
            return "step limit"
        if tool == "publish_entry" and not confirmed:
            return "confirmation required"

        signature = (tool, json.dumps(arguments, sort_keys=True))
        if self.calls[signature] >= self.max_repeats:
            return "repeat limit"
        self.calls[signature] += 1
        self.remaining_steps -= 1
        return "allowed"


if __name__ == "__main__":
    guards = AgentGuardrails(max_steps=2, max_repeats=1)
    entry = {"term": "Watershed", "edition": 1}
    assert guards.authorize("lookup_entry", entry) == "allowed"
    assert guards.authorize("lookup_entry", dict(reversed(list(entry.items())))) == "repeat limit"
    assert guards.authorize("publish_entry", entry) == "confirmation required"
    assert guards.authorize("publish_entry", entry, confirmed=True) == "allowed"
    assert guards.authorize("lookup_entry", {"term": "Tributary"}) == "step limit"
```

Only authorized calls consume this tool budget. Create a new instance for
each run. Limit model requests separately, since a run can keep requesting
model output without dispatching a tool. Check the context budget using
the model's token accounting, including the messages and tool schemas.

### Prompt Injection Defense

Treat retrieved pages and tool results as untrusted data. Keep them in
structured fields separate from application instructions. This preserves
provenance for inspection, while the model can still be influenced by the
contents. [@owaspAgentsPromptInjection, Structured Prompts with Clear Separation]

Enforce permissions in application code at the tool boundary. Scope
available tools to the task, validate each proposed call against its
schema and the current user's permissions, and use trusted application
state for confirmation of consequential actions. A model-generated
proposal has to pass these checks before it can cause a side effect.
[@owaspAgentsPromptInjection, Secure Implementation Pipeline]

**Reader task.** A user asks for a summary of a public document. What
tools should the summarizer have? Give it the read access needed for the
document and return the summary through the existing response channel.
In a test, verify available tools and recorded actions as well as the
summary text. [@owaspAgentsPromptInjection, Best Practices Checklist]

### Cost and Latency Monitoring

Use the input and output rates from your deployment's pricing schedule.
This example measures elapsed time for each successful model request
alongside estimated token charges and tool-call counts. To measure the
latency of the entire agent run, time the outer loop, including tool execution.

```python
from dataclasses import dataclass, field
from time import perf_counter
from types import SimpleNamespace


@dataclass
class AgentMetrics:
    input_usd_per_million: float
    output_usd_per_million: float
    iterations: int = 0
    tool_calls: dict[str, int] = field(default_factory=dict)
    input_tokens: int = 0
    output_tokens: int = 0
    total_model_seconds: float = 0.0

    @property
    def estimated_cost_usd(self) -> float:
        input_cost = self.input_tokens * self.input_usd_per_million
        output_cost = self.output_tokens * self.output_usd_per_million
        return (input_cost + output_cost) / 1_000_000

    def measure_request(self, request, *, clock=perf_counter):
        started = clock()
        response = request()
        self.total_model_seconds += clock() - started
        self.record_response(response)
        return response

    def record_response(self, response):
        self.iterations += 1
        self.input_tokens += response.usage.input_tokens
        self.output_tokens += response.usage.output_tokens
        for block in response.content:
            if block.type == "tool_use":
                self.tool_calls[block.name] = self.tool_calls.get(block.name, 0) + 1


# Local example with illustrative rates and a fabricated response.
metrics = AgentMetrics(input_usd_per_million=2.0, output_usd_per_million=8.0)
response = SimpleNamespace(
    usage=SimpleNamespace(input_tokens=1000, output_tokens=250),
    content=[
        SimpleNamespace(type="tool_use", name="lookup"),
        SimpleNamespace(type="text", text="Done"),
    ],
)
ticks = iter((10.0, 10.25))
assert metrics.measure_request(lambda: response, clock=ticks.__next__) is response
assert metrics.iterations == 1
assert metrics.tool_calls == {"lookup": 1}
assert metrics.estimated_cost_usd == 0.004
assert metrics.total_model_seconds == 0.25
```

---

## Agent Evals

Agents are harder to eval than single-call LLMs. The output is not just a text
response — it's a *trajectory*: which tools were called, in what order, with
what inputs, leading to what final state.

```
┌─────────────────────────────────────────────────────────────────────┐
│  WHAT TO EVAL IN AGENTS                                             │
│                                                                     │
│  Final answer quality    — standard LLM eval (see 02-EVALS)         │
│  Tool selection          — did it call the right tools?             │
│  Tool call arguments     — correct inputs to each tool?             │
│  Trajectory efficiency   — unnecessary tool calls?                  │
│  Error recovery          — handled tool failure gracefully?         │
│  Termination             — stopped when it should?                  │
│  Side effect correctness — right actions taken in right order?      │
└─────────────────────────────────────────────────────────────────────┘
```

### Trajectory Recording

Trajectory eval requires capturing the full message sequence — including all tool calls
and tool results — for each agent run. Without recording, you can only eval the final
answer; you lose visibility into whether the agent took a sane path to get there.

```python
from collections import Counter
from dataclasses import dataclass, field

@dataclass
class TrajectoryStep:
    turn: int
    tool_name: str
    tool_input: dict
    tool_result: str

@dataclass
class AgentTrajectory:
    goal: str
    steps: list[TrajectoryStep] = field(default_factory=list)
    final_answer: str = ""

    def record_tool_call(self, turn: int, name: str, inputs: dict, result: str):
        self.steps.append(TrajectoryStep(turn, name, inputs, result))

    def tool_sequence(self) -> list[str]:
        return [s.tool_name for s in self.steps]

    def to_dict(self) -> dict:
        return {
            "goal": self.goal,
            "steps": [vars(s) for s in self.steps],
            "final_answer": self.final_answer,
        }

trajectory = AgentTrajectory(goal="Look up the meaning of checkpoint")
trajectory.record_tool_call(
    1, "lookup_term", {"term": "checkpoint"}, "Saved state used to resume a run."
)
trajectory.final_answer = "Saved state used to resume a run."
```

### Trajectory Assertions

Run this block after the recording example. It checks both an accepted
trajectory and a rejected argument. Ordered checks require an exact
sequence. Unordered checks require at least the expected number of calls
to each named tool.

```python
def assert_trajectory(
    trajectory: AgentTrajectory,
    expected_tools: list[str],
    require_order: bool = True,
    check_args: dict[str, dict] | None = None,
) -> dict:
    """
    Assert that an agent took the expected tool path.

    expected_tools: ["get_customer", "check_plan", "update_plan"]
    check_args:     {"update_plan": {"plan_tier": "pro"}}  # subset match
    """
    actual = trajectory.tool_sequence()
    results = {"passed": True, "failures": []}

    if require_order:
        if actual != expected_tools:
            results["passed"] = False
            results["failures"].append(
                f"Tool sequence mismatch.\n  Expected: {expected_tools}\n  Actual:   {actual}"
            )
    else:
        missing = Counter(expected_tools) - Counter(actual)
        for tool, count in missing.items():
            results["passed"] = False
            results["failures"].append(f"Missing {count} call(s) to '{tool}'")

    if check_args:
        for tool in check_args.keys() - set(actual):
            results["passed"] = False
            results["failures"].append(f"No calls to '{tool}' to check arguments")
        for step in trajectory.steps:
            if step.tool_name in check_args:
                expected_args = check_args[step.tool_name]
                for k, v in expected_args.items():
                    if k not in step.tool_input or step.tool_input[k] != v:
                        results["passed"] = False
                        results["failures"].append(
                            f"Tool '{step.tool_name}' arg '{k}': "
                            f"expected {v!r}, got {step.tool_input.get(k, '<missing>')!r}"
                        )

    return results

# Example assertion in a test
result = assert_trajectory(
    trajectory,
    expected_tools=["lookup_term"],
    check_args={"lookup_term": {"term": "checkpoint"}},
)
assert result["passed"], "\n".join(result["failures"])

rejected = assert_trajectory(
    trajectory,
    expected_tools=["lookup_term"],
    check_args={"lookup_term": {"term": "interrupt"}},
)
assert not rejected["passed"] and "arg 'term'" in rejected["failures"][0]
```

### Tooling for Trajectory Eval

```
┌─────────────────────────────────────────────────────────────────┐
│  TOOL              │  TRAJECTORY SUPPORT                        │
├────────────────────┼─────────────────────────────────────────────┤
│  LangSmith         │  Full trace capture natively; every tool   │
│                    │  call, input, output, timing stored.        │
│                    │  UI shows trace tree. Dataset builder pulls │
│                    │  prod traces into eval set.                 │
├────────────────────┼─────────────────────────────────────────────┤
│  Braintrust        │  Trajectory eval via Span API; log each     │
│                    │  tool call as a child span; eval on full    │
│                    │  trace or individual spans independently.   │
├────────────────────┼─────────────────────────────────────────────┤
│  Roll your own     │  JSON trajectory files (see above) + pytest │
│                    │  assertions. Zero dependency. Full control. │
└─────────────────────────────────────────────────────────────────┘
```

LangSmith is the lowest-friction option if you're already using LangChain: add
`LANGCHAIN_TRACING_V2=true` and every agent run is automatically captured as a
trace tree — no instrumentation code required.

Compare actual `[tool_name, tool_input]` sequences against expected trajectories.

---

## Common Confusion Points

**Agent vs. Chain**: A chain has a fixed number of steps defined at author time.
An agent has an unbounded loop — the model decides at runtime whether to continue.
Use chains for predictable pipelines; agents for open-ended tasks.

**Tool calling vs. function calling**: Anthropic calls it "tool use," OpenAI calls
it "function calling." Same concept. The model emits a structured block requesting
execution of a named function with JSON arguments. The API never calls the function
itself — that's always your code.

**"Agentic" ≠ "more capable"**: Adding more tools and more loop iterations doesn't
make an agent smarter. It makes it more expensive, slower, and harder to debug.
The best agents have the minimum necessary tools and tight max_iteration caps.

**Memory vs. context**: "Memory" in LangChain abstractions usually means "what's
in the messages array." This is not external memory — it's just the context window.
True external memory requires a vector store + retrieval step.

**Subagents share no memory by default**: In a multi-agent system, each subagent
call starts with a fresh context. If you need shared knowledge, you must explicitly
pass it as context — either as a text summary or retrieved from a shared store.

**LangGraph vs. LangChain agents**: LangChain's `AgentExecutor` is the older
pattern — imperative loop with limited state control. LangGraph is the new pattern —
explicit state machine with persistence, branching, and human-in-the-loop built in.
New projects should use LangGraph.

---

## Cross-References

- `ai-engineering/03-ORCHESTRATION.md` — framework substrate for tool use, state, and graph control.
- `ai-engineering/02-EVALS-HARNESS.md` — trajectory evals for agent behavior, not just final answers.
- `security-engineering/01-THREAT-MODELING.md` — prompt injection, tool trust boundaries, and side-effect control.

## Decision Cheat Sheet

| If you need to diagnose... | Start With | Key Caveat |
|---|---|---|
| Whether the workload needs an agent | Count unknown steps and tool decisions | Fixed workflows should stay prompt chains; autonomy is for runtime branching |
| Why an agent loops or stalls | Tool-call trace plus max-iteration boundary | A higher iteration cap masks ambiguity; fix goals, observations, or stop criteria |
| Whether memory is helping | Compare in-context, retrieved, and persisted state separately | "Memory" is several mechanisms; mixing them hides which state caused the behavior |
| Whether multi-agent design is justified | Role boundaries and handoff contracts | Subagents help when expertise or context differs, not when one prompt could branch |
| Whether LangGraph is the right substrate | Stateful routing, resumability, and approvals | Graph structure should reflect actual control states, not framework enthusiasm |
| Whether a tool should be exposed | Capability, input schema, and blast radius | Tool access is an authorization surface; narrow it before relying on model judgment |
| Whether human approval is required | Destructive, external, or irreversible actions | Approval must interrupt before action, not merely log after the tool fires |
| Whether production traces are actionable | Step-level spans with prompt, tool, and observation data | Aggregate success rates will not explain which loop decision failed |
