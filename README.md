# Maestro

Open-source multi-agent CTF solving platform, initially based on [Veria Labs' CTF Agent](https://github.com/verialabs/ctf-agent).

Maestro is being adapted incrementally. This branch focuses on safe defaults for the maintainer's 8 GB RAM laptop, manual flag handling, and a reliable first Gemini solver path.

## Current starter profile

- One default solver: `google/gemini-3-flash-preview`
- One active challenge by default
- Docker sandbox limit: 2 GB RAM and 1 CPU
- Docker build parallelism capped at two jobs for native builds
- Flags are reported as candidates and are **never submitted automatically**
- Sandbox drops all Linux capabilities except `SYS_PTRACE` and `NET_RAW`; `no-new-privileges` is enabled

Gemini API access, model availability, and free-tier quotas depend on account, region, and Google's current policies. A free tier is not guaranteed.

## Requirements

- Python 3.14+
- [uv](https://docs.astral.sh/uv/)
- Docker Engine
- A Gemini API key for the default solver
- A CTFd token if you want to retrieve challenges from a CTFd instance

## Install

```bash
uv sync
cp .env.example .env
```

Add your `GEMINI_API_KEY` and CTFd settings to `.env`.

## Build the sandbox image

Run from the repository root:

```bash
docker build -f sandbox/Dockerfile.sandbox -t ctf-sandbox .
```

The image installs the CTF toolchain once. Each solver then receives its own isolated container and workspace.

## First run: one challenge

First pull a challenge into the local `challenges/` directory (or place a challenge there manually). The challenge directory must contain `metadata.yml` and, if applicable, a `distfiles/` directory.

```bash
uv run ctf-solve \
  --ctfd-url https://ctf.example.com \
  --ctfd-token YOUR_CTFD_TOKEN \
  --challenge challenges/CHALLENGE_SLUG \
  --models google/gemini-3-flash-preview \
  --no-submit \
  -v
```

The solver reports a flag candidate in its output. Verify and submit it yourself on the CTF platform.

## Coordinator limitation

The existing full-competition coordinator currently uses Claude Agent SDK or Codex App Server. Gemini is supported as a solver, **not yet as a coordinator backend**. Without Claude/Codex CLI access, use the single-challenge workflow above for now. A provider-neutral Python coordinator is a planned Maestro adaptation.

## Configuration

Environment variables are loaded from `.env`. Important settings:

```env
GEMINI_API_KEY=
CTFD_URL=https://ctf.example.com
CTFD_TOKEN=
MAX_CONCURRENT_CHALLENGES=1
CONTAINER_MEMORY_LIMIT=2g
CONTAINER_CPU_LIMIT=1.0
```

You can override the solver model with repeated `--models` options. Increasing concurrency or sandbox limits on an 8 GB machine can cause memory pressure; change these only after testing.

## Project direction

Planned work includes specialist agents (Web, Crypto, Forensics, OSINT, Reverse, Pwn, Misc, Stego, Network), a reusable CTF skills catalogue, persistent Failure Ledger, evidence-backed reports (`result.json`, `readmectf.md`, artifacts), and additional challenge-platform connectors.

The first implementation pass does not yet deliver all of these features.

## License

This fork retains the upstream MIT license and notices. See [LICENSE](LICENSE).
