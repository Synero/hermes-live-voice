"""Behavior of the per-engine voice storage in `desktop/plugin.js` (#32).

Runs the real helpers in node against an in-memory `ctx.storage`.
"""
from __future__ import annotations

import json
import subprocess
from pathlib import Path

PLUGIN_JS = Path(__file__).resolve().parents[1] / "desktop" / "plugin.js"


def _run(steps: str, initial: dict | None = None) -> dict:
    src = PLUGIN_JS.read_text(encoding="utf-8")
    block = src[src.index("const KEY_VOICE = "):src.index("const SENTINEL_DEFAULT")]
    script = f"""
const navigator = {{ language: 'en' }}
{block}
const store = new Map(Object.entries({json.dumps(initial or {})}))
const ctx = {{ storage: {{ get: k => store.get(k), set: (k, v) => store.set(k, v) }} }}
const out = {{}}
{steps}
process.stdout.write(JSON.stringify(out))
"""
    result = subprocess.run(["node", "-e", script], capture_output=True, text=True, timeout=30)
    assert result.returncode == 0, result.stderr
    return json.loads(result.stdout)


def test_each_engine_keeps_its_own_voice_across_switches():
    out = _run("""
writeVoiceFor(ctx, 'codex', 'sol')
writeVoiceFor(ctx, 'hermes', 'cedar')
out.codex = readVoiceFor(ctx, 'codex')
out.hermes = readVoiceFor(ctx, 'hermes')
""")
    assert out == {"codex": "sol", "hermes": "cedar"}


def test_a_voice_the_engine_cannot_speak_is_not_stored():
    out = _run("""
writeVoiceFor(ctx, 'codex', 'sol')
writeVoiceFor(ctx, 'codex', 'marin')
out.codex = readVoiceFor(ctx, 'codex')
""")
    assert out == {"codex": "sol"}


def test_legacy_single_voice_is_migrated_to_its_engine():
    out = _run("""
out.codex = readVoiceFor(ctx, 'codex')
out.hermes = readVoiceFor(ctx, 'hermes')
""", initial={"voice.v3": "juniper"})
    assert out == {"codex": "juniper", "hermes": "marin"}


def test_corrupt_storage_falls_back_to_engine_defaults():
    out = _run("""
out.codex = readVoiceFor(ctx, 'codex')
out.hermes = readVoiceFor(ctx, 'hermes')
""", initial={"voices.v1": "[not json"})
    assert out == {"codex": "cove", "hermes": "marin"}
