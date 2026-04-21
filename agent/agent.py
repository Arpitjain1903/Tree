#!/usr/bin/env python3
"""
Daily Reflection Tree — CLI Agent
Deterministic. No LLM at runtime. Same answers → same path → same reflection.

Usage:
    python agent.py                         # uses ../tree/reflection-tree.json
    python agent.py path/to/tree.json       # use a custom tree file
    python agent.py --record transcript.md  # save session transcript
"""

import json
import re
import sys
import time
import textwrap
from pathlib import Path
from datetime import datetime

# Enforce UTF-8 encoding for Windows terminals printing box-drawing characters
if sys.stdout.encoding.lower() != 'utf-8':
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except AttributeError:
        pass


# ─────────────────────────────────────────────────────────────────────────────
# TERMINAL FORMATTING
# ─────────────────────────────────────────────────────────────────────────────

W = 62  # wrap width

RESET  = "\033[0m"
DIM    = "\033[2m"
BOLD   = "\033[1m"
ITALIC = "\033[3m"
CYAN   = "\033[36m"
GREEN  = "\033[32m"
YELLOW = "\033[33m"
GRAY   = "\033[90m"


def wrap(text: str, indent: str = "  ") -> str:
    """Wrap and indent a block of text."""
    lines = []
    for paragraph in text.split("\n"):
        if paragraph.strip() == "":
            lines.append("")
        else:
            wrapped = textwrap.wrap(paragraph, width=W - len(indent))
            for line in wrapped:
                lines.append(indent + line)
    return "\n".join(lines)


def styled(text: str) -> str:
    """Convert *markdown-like* emphasis to ANSI codes."""
    text = re.sub(r'\*(.+?)\*', ITALIC + r'\1' + RESET, text)
    return text


def print_text(text: str, color: str = "", indent: str = "  "):
    """Pretty-print a block of text with optional color."""
    formatted = wrap(styled(text), indent)
    if color:
        print(color + formatted + RESET)
    else:
        print(formatted)
    print()


def divider(char: str = "─", label: str = ""):
    if label:
        pad = (W - len(label) - 4) // 2
        print(f"\n{GRAY}{'─' * pad}  {label}  {'─' * pad}{RESET}\n")
    else:
        print(f"\n{GRAY}{'─' * W}{RESET}\n")


def header():
    print(f"\n{BOLD}{'═' * W}")
    print(f"   Daily Reflection Tree")
    print(f"{'═' * W}{RESET}\n")


# ─────────────────────────────────────────────────────────────────────────────
# TREE LOADING
# ─────────────────────────────────────────────────────────────────────────────

def load_tree(path: str) -> dict:
    """Load tree from JSON file, indexed by node id."""
    with open(path, encoding="utf-8") as f:
        nodes = json.load(f)
    return {n["id"]: n for n in nodes}


# ─────────────────────────────────────────────────────────────────────────────
# STATE HELPERS
# ─────────────────────────────────────────────────────────────────────────────

def record_signal(state: dict, signal: str):
    """Parse 'axis1:internal' and tally it in state."""
    if not signal or ":" not in signal:
        return
    axis, value = signal.split(":", 1)
    if axis not in state["signals"]:
        state["signals"][axis] = {}
    counts = state["signals"][axis]
    counts[value] = counts.get(value, 0) + 1


def get_dominant(axis_signals: dict) -> str:
    """Return the most-tallied signal value for an axis."""
    if not axis_signals:
        return "mixed"
    return max(axis_signals, key=axis_signals.get)


def interpolate(text: str, answers: dict) -> str:
    """Replace {NODE_ID.answer} placeholders with stored answers."""
    def replacer(m):
        node_id = m.group(1)
        return answers.get(node_id, m.group(0))
    return re.sub(r'\{(\w+)\.answer\}', replacer, text)


# ─────────────────────────────────────────────────────────────────────────────
# DYNAMIC SUMMARY BUILDER
# ─────────────────────────────────────────────────────────────────────────────

def build_summary(state: dict) -> str:
    axis1 = get_dominant(state["signals"].get("axis1", {}))
    axis2 = get_dominant(state["signals"].get("axis2", {}))
    axis3 = get_dominant(state["signals"].get("axis3", {}))

    axis1_lines = {
        "internal": (
            "On agency — you stayed connected to your own hand in things. "
            "Not control. Just authorship."
        ),
        "mixed": (
            "On agency — you moved between steering and reacting. "
            "That's honest. The fact that you can see both is the point."
        ),
        "external": (
            "On agency — today the current was strong and it showed. "
            "But you looked for your moment of choice, even retroactively. "
            "That's the muscle."
        ),
        "soft": (
            "On agency — you saw your contribution even when you shared the credit. "
            "That's a quiet kind of ownership."
        ),
    }

    axis2_lines = {
        "contribution": (
            "On contribution — your default was to give, "
            "and you didn't need a receipt."
        ),
        "blend": (
            "On contribution — you moved between giving and receiving, "
            "and you noticed the difference. That noticing is the lever."
        ),
        "entitlement": (
            "On contribution — you tracked the gap between effort and recognition. "
            "The gap may be real. But now you know where the attention was going."
        ),
    }

    axis3_lines = {
        "altrocentric": (
            "On radius — your concern reached beyond yourself today. "
            "You saw someone and moved. That's where most meaning lives."
        ),
        "emerging": (
            "On radius — you noticed others even when you couldn't always act. "
            "Awareness is the first step. The action follows naturally once it's there."
        ),
        "selfcentric": (
            "On radius — today was inward-focused, and maybe it needed to be. "
            "Tomorrow: just one person. That's all it takes to widen the radius."
        ),
    }

    a1 = axis1_lines.get(axis1, "On agency — you engaged with the day.")
    a2 = axis2_lines.get(axis2, "On contribution — you navigated the day.")
    a3 = axis3_lines.get(axis3, "On radius — you were present for what you could be.")

    closing = (
        "\nOne thing to carry forward: the smallest moment of intention today "
        "— the one you almost didn't count — is probably the most honest signal "
        "of who you're becoming."
    )

    return f"{a1}\n\n{a2}\n\n{a3}\n{closing}"


# ─────────────────────────────────────────────────────────────────────────────
# ROUTING
# ─────────────────────────────────────────────────────────────────────────────

def route(node: dict, state: dict, tree: dict) -> dict | None:
    """Evaluate routing rules and return the target node."""
    for r in node.get("routes", []):
        cond = r["condition"]
        stored = state["answers"].get(cond["node"], "")
        if stored in cond["answer_in"]:
            return tree.get(r["target"])
    # Fallback: use target field
    fallback = node.get("target")
    if fallback:
        return tree.get(fallback)
    return None


def next_node(node: dict, tree: dict) -> dict | None:
    """Follow target or find first child by parentId."""
    target = node.get("target")
    if target:
        return tree.get(target)
    # Find child
    for n in tree.values():
        if n.get("parentId") == node["id"]:
            return n
    return None


# ─────────────────────────────────────────────────────────────────────────────
# NODE PROCESSORS
# ─────────────────────────────────────────────────────────────────────────────

def process_start(node, state, tree, transcript):
    divider(label="REFLECTION")
    print_text(node["text"], CYAN)
    transcript.append(f"**[START]** {node['text']}\n")
    time.sleep(1.2)
    return next_node(node, tree)


def process_question(node, state, tree, transcript):
    divider()
    text = interpolate(node["text"], state["answers"])
    print_text(text)
    transcript.append(f"**Q:** {text}\n")

    options = node["options"]
    for i, opt in enumerate(options, 1):
        print(f"  {GRAY}{i}.{RESET} {opt}")
    print()

    while True:
        try:
            raw = input(f"  {CYAN}›{RESET} ").strip()
            idx = int(raw) - 1
            if 0 <= idx < len(options):
                chosen = options[idx]
                print(f"\n  {GREEN}✓{RESET}  {BOLD}{chosen}{RESET}\n")
                transcript.append(f"**A:** {chosen}\n")
                state["answers"][node["id"]] = chosen
                if node.get("signal"):
                    record_signal(state, node["signal"])
                time.sleep(0.4)
                return next_node(node, tree)
            else:
                print(f"  {YELLOW}Please enter a number 1–{len(options)}.{RESET}")
        except (ValueError, EOFError):
            print(f"  {YELLOW}Please enter a number 1–{len(options)}.{RESET}")
        except KeyboardInterrupt:
            print(f"\n\n  {DIM}Session ended early.{RESET}\n")
            sys.exit(0)


def process_decision(node, state, tree, transcript):
    return route(node, state, tree)


def process_reflection(node, state, tree, transcript):
    divider(label="Reflection")
    text = interpolate(node["text"], state["answers"])
    print_text(text, ITALIC)
    transcript.append(f"**[Reflection]** {text}\n")
    if node.get("signal"):
        record_signal(state, node["signal"])
    try:
        input(f"  {GRAY}[Enter to continue]{RESET}\n")
    except KeyboardInterrupt:
        pass
    return tree.get(node["target"]) if node.get("target") else next_node(node, tree)


def process_bridge(node, state, tree, transcript):
    divider()
    print(f"  {DIM}· · ·{RESET}\n")
    print_text(node["text"], DIM)
    transcript.append(f"**[→]** {node['text']}\n")
    time.sleep(1.2)
    return tree.get(node["target"]) if node.get("target") else next_node(node, tree)


def process_summary(node, state, tree, transcript):
    divider(label="Today's Reflection")
    summary_text = build_summary(state)
    print_text(summary_text)
    transcript.append(f"**[Summary]**\n{summary_text}\n")
    try:
        input(f"  {GRAY}[Enter to finish]{RESET}\n")
    except KeyboardInterrupt:
        pass
    return next_node(node, tree)


def process_end(node, state, tree, transcript):
    divider()
    print_text(node["text"], CYAN)
    transcript.append(f"**[END]** {node['text']}\n")
    return None


# ─────────────────────────────────────────────────────────────────────────────
# MAIN AGENT LOOP
# ─────────────────────────────────────────────────────────────────────────────

PROCESSORS = {
    "start":      process_start,
    "question":   process_question,
    "decision":   process_decision,
    "reflection": process_reflection,
    "bridge":     process_bridge,
    "summary":    process_summary,
    "end":        process_end,
}


def run(tree: dict, record_path: str | None = None):
    state = {
        "answers": {},
        "signals": {},
        "path": [],
    }
    transcript = [f"# Reflection Session — {datetime.now().strftime('%Y-%m-%d %H:%M')}\n\n"]

    header()

    current = tree.get("START")
    while current is not None:
        state["path"].append(current["id"])
        processor = PROCESSORS.get(current["type"])
        if processor is None:
            # Unknown node type — skip forward
            current = next_node(current, tree)
            continue
        current = processor(current, state, tree, transcript)

    if record_path:
        transcript.append(f"\n---\n**Path taken:** {' → '.join(state['path'])}\n")
        with open(record_path, "w", encoding="utf-8") as f:
            f.write("\n".join(transcript))
        print(f"\n  {DIM}Transcript saved: {record_path}{RESET}\n")


# ─────────────────────────────────────────────────────────────────────────────
# ENTRY POINT
# ─────────────────────────────────────────────────────────────────────────────

def main():
    args = sys.argv[1:]
    record_path = None
    tree_path = None

    i = 0
    while i < len(args):
        if args[i] == "--record" and i + 1 < len(args):
            record_path = args[i + 1]
            i += 2
        else:
            tree_path = args[i]
            i += 1

    if tree_path is None:
        # Default: look relative to this script
        tree_path = Path(__file__).parent.parent / "tree" / "reflection-tree.json"

    tree_path = Path(tree_path)
    if not tree_path.exists():
        print(f"Tree file not found: {tree_path}")
        sys.exit(1)

    tree = load_tree(str(tree_path))
    run(tree, record_path)


if __name__ == "__main__":
    main()

