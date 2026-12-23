# Changelog

All notable changes to this plugin. Versions follow [semantic versioning](https://semver.org/);
while the plugin is in preview (0.x), a minor version can change behavior.

## Unreleased

### Added

- Optional `TALK_ANSWER_LANGUAGE` / `answerLanguage` starting-language override, including regional
  variants, for voice instructions, policies, localized tool messages and Codex threads. Request-language
  behavior remains the fallback, and custom language directives still take precedence
  ([#36](https://github.com/Synero/hermes-live-voice/issues/36)).

## 0.3.0

### Added

- German UI, with English as the fallback for any other browser language. The Codex voice picker
  now lists the schema-backed GPT-Live voices grouped by language
  ([#26](https://github.com/Synero/hermes-live-voice/pull/26)). Thanks
  [@Simperdy](https://github.com/Simperdy).
- A "Using a call" section in the README: how barge-in works, which chat a spoken request goes
  to, and how results come back. Prompted by the questions in
  [#27](https://github.com/Synero/hermes-live-voice/issues/27), thanks
  [@yuzilongleif-collab](https://github.com/yuzilongleif-collab).
- `CONTRIBUTING.md`, issue forms and a pull request template.

### Fixed

- Named profiles are found under a custom `HERMES_HOME` (Docker and other non-default setups)
  instead of only under `~/.hermes/profiles`
  ([#35](https://github.com/Synero/hermes-live-voice/pull/35)). Thanks
  [@PoOwAa](https://github.com/PoOwAa).
- No more silent calls when the answer delivers the bot's audio track with an empty `streams[]`.
  A blocked autoplay now shows "Tap to enable audio" in the transcript, and a failing output
  device no longer stops playback ([#31](https://github.com/Synero/hermes-live-voice/pull/31),
  fixes [#30](https://github.com/Synero/hermes-live-voice/issues/30)). Thanks
  [@jacebenson](https://github.com/jacebenson).
- Each voice engine keeps its own chosen voice. Switching engines, or the automatic fallback when
  the plan runs out of quota, no longer resets your Codex voice
  ([#32](https://github.com/Synero/hermes-live-voice/pull/32)). Thanks
  [@jacebenson](https://github.com/jacebenson).
- After a new Codex login, the next call restarts the plugin's `codex app-server`, so it stops
  failing with `token_revoked` until the process is killed by hand
  ([#28](https://github.com/Synero/hermes-live-voice/issues/28)). Thanks
  [@AdriSchmi](https://github.com/AdriSchmi) for the careful diagnosis.
- Error banner: an upstream Codex error that only quotes a 404 is no longer shown as "backend not
  loaded". When ChatGPT answers 404 on the realtime endpoint, the banner says the signed-in plan
  probably does not include Live Voice, and keeps the upstream detail
  ([#22](https://github.com/Synero/hermes-live-voice/issues/22),
  [#25](https://github.com/Synero/hermes-live-voice/pull/25)).
- Bot picker: bots whose profile does not enable `talk-desktop` are left out (and listed as
  hidden), and "Plugin not found" explains the per-profile fix
  ([#23](https://github.com/Synero/hermes-live-voice/issues/23)). A bot picked by hand stays
  picked across window switches and reloads; auto mode still follows the focused window
  ([#24](https://github.com/Synero/hermes-live-voice/issues/24)). Thanks
  [@guruor](https://github.com/guruor) for the three precise reports.

## 0.2.6

The plugin no longer holds, refreshes or rewrites a Codex token
([#20](https://github.com/Synero/hermes-live-voice/issues/20)). On the ChatGPT-subscription lane
Hermes signs the Realtime client-secret request itself (`credentialed_provider_request`,
NousResearch/hermes-agent#136117) with its own locked refresh, the plan usage panel reads Hermes's
read-only `fetch_account_usage`, and "Sign out" no longer deletes `~/.codex/auth.json` (it points
at `hermes auth logout openai-codex`). The bundled `talk_auth` is pinned in-process so an installed
`hermes-talk` cannot add a second refresher. `plugin.yaml` now declares
`requires_auth: [openai-codex]` and needs Hermes `>=0.21.7`. API-key lanes and the gpt-live-1
app-server lane are unchanged. Codex refresh tokens are single-use, so two refreshers racing
signed users out of Hermes and the Codex CLI.

## 0.2.5

- No bot name is hardcoded any more: when no bot profile is chosen the voice identity uses the
  host `agent.name` from config, falling back to "Hermes"
  ([#16](https://github.com/Synero/hermes-live-voice/pull/16)).
- The "[voice] reply briefly" note no longer shows up inside the chat bubble on hosts that support
  the voice-live surface; it only reaches the model
  ([#17](https://github.com/Synero/hermes-live-voice/pull/17)).
- README has a real demo recording and screenshots
  ([#18](https://github.com/Synero/hermes-live-voice/pull/18)).

## 0.2.4

- Tooltips and visible UI messages follow the browser language, with English as the fallback
  ([#13](https://github.com/Synero/hermes-live-voice/pull/13), fixes
  [#12](https://github.com/Synero/hermes-live-voice/issues/12)). Thanks
  [@photogeek134](https://github.com/photogeek134) for the report.
- Codex Live start: the compatibility retry only drops optional fields the app-server actually
  names, and fails closed with a clear error (`LIVE_HANDOFF_NO_SOPORTADO`) if client-managed
  handoff is not supported ([#14](https://github.com/Synero/hermes-live-voice/pull/14)). Thanks
  [@mziada](https://github.com/mziada) for the report.
- Clear explanation when the backend half is not mounted ("Method Not Allowed")
  ([#11](https://github.com/Synero/hermes-live-voice/pull/11), fixes
  [#9](https://github.com/Synero/hermes-live-voice/issues/9), reported by
  [@EgilSandfeld](https://github.com/EgilSandfeld)).
- `SECURITY.md` with private vulnerability reporting
  ([#10](https://github.com/Synero/hermes-live-voice/pull/10)).

## 0.2.3

- Live Voice panels stay open when focus moves.
- The Codex device code is captured without ANSI escape codes, so the login code is readable.
- README rewritten: architecture, install from the plugin catalog, troubleshooting.

## 0.2.2

Identity and language polish, on top of community fixes by
[@tillstriegel](https://github.com/tillstriegel)
([#4](https://github.com/Synero/hermes-live-voice/pull/4)). The voice identity prompt no longer
hardcodes the owner's name, the model-facing voice context follows the session language (es/en),
and the delegated-thread recovery path keeps that language. The transcript's user label is
localized ("Tú"/"You") rather than a hardcoded name.

## 0.2.1

Audit fixes ([#1](https://github.com/Synero/hermes-live-voice/issues/1), thanks
[@whyyagswhy](https://github.com/whyyagswhy)):

- The backend imports its bundled `talk_vendor` fallback on fresh installs.
- A concurrent `/session` pair no longer deadlocks the event loop.
- App-server RPC correlation survives reader-buffer pruning.
- `/codexlive/interrupt` runs off the event loop.
- `CODEX_HOME` is honored across login, backup and logout.
- When an older app-server drops `clientManagedHandoffs`, the desktop shows a notice instead of
  failing silently.
- The desktop interrupt call sends a plain object body, and a muted mic can no longer be unmuted
  by barge-in.

## 0.2.0

Call controls (mute button, hover states) and delegation hardening: voice-side delegation policy,
TTS-friendly reply note, filler filter, task queue, and neutralized background thread turns.

## 0.1.0

Initial public preview.
