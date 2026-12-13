# Contributing

Thanks for helping. Bug reports, questions and pull requests are all welcome.

## Reporting a bug or asking a question

Open an issue with the matching form. A useful report has:

- the plugin version (`plugin.yaml`) or commit, the Hermes version, and the `codex --version`;
- the setup: same machine, or desktop app on one machine and backend on a server;
- the voice engine (Codex Live-1 or gpt-realtime) and whether "Work in the chat" is on;
- what you did, what you expected and what happened, with the banner text or a log excerpt.

Remove tokens, account ids and personal data from logs before you paste them.

Security problems never go in a public issue. Follow [SECURITY.md](SECURITY.md).

## Working on the code

The plugin has two halves and no build step:

- `dashboard/plugin_api.py` is the backend, mounted by the Hermes dashboard under
  `/api/plugins/talk-desktop/`. `dashboard/talk_vendor/` is a bundled MIT copy of parts of
  hermes-talk; keep its upstream headers.
- `desktop/plugin.js` is the desktop half: one ES module loaded by Hermes Desktop. It may only
  import `react`, `react/jsx-runtime` and `@hermes/plugin-sdk`.

To try a change, copy the repo to `$HERMES_HOME/plugins/talk-desktop`, restart the dashboard
(plugin routes mount only at startup) and reload desktop plugins in the app
(`Ctrl/Cmd+K` then "Reload desktop plugins").

## Tests

```bash
pip install pytest fastapi pyyaml httpx
python -m pytest -q
node --check desktop/plugin.js
bash tools/plugin-load-test.sh
```

The suite runs offline: no network, no `codex` binary, no credentials. Please keep it that way.
A bug fix should come with a test that fails before the fix.

## Pull requests

- One topic per pull request. Small ones get reviewed first.
- Describe what changes for the user, and how you verified it (tests, and a real call if you
  could make one).
- Every message shown in the UI goes through `tr(es, en)`, with a German entry in the `DE`
  catalog. A test checks the catalog.
- Do not commit tokens, `auth.json`, `settings.json` or personal names in prompts or UI text.
- If a change needs a newer Hermes or Codex, say so in the description and update
  `requires_hermes` in `plugin.yaml`.

By contributing you agree that your work is released under the [MIT License](LICENSE).
