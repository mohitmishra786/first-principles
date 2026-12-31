# Installation and context

## What the tests establish

The [Agent Skills specification](https://agentskills.io/specification)
describes a leaf with frontmatter, instructions and optional resources.
All 31 leaves pass this project's narrower plain-scalar schema and
the [skills CLI](https://github.com/vercel-labs/skills/blob/main/docs/creating-skills.md)
walked the three levels below skills/. No category contains a SKILL.md.

We used Node 24 and skills 1.12.2. The CLI requires Node 22.20 or newer.
Run from the matching checkout. The GitHub command reads the public
repository and needs no account. Do not add a token to a URL.

```sh
python3 tools/discovery.py --matrix
python3 tools/discovery.py --matrix --github
```

The first command compares listing, then installs each skill separately
for Codex and executes its checks from a fresh copy of the installed files.
The matrix also selects all 31 together for four client targets and compares
the two resulting sets of 31 copies to the sources byte for byte. The second
command repeats this using the GitHub repository. Tests run in disposable
projects and use --copy. These checks do not exercise global installs, remote
client discovery or answer generation.

| Target | Documentation reviewed | Observed project installation | Runtime evidence |
| --- | --- | --- | --- |
| [Codex](https://developers.openai.com/codex/skills/) | Project .agents/skills and explicit invocation | Individual and multiple, resources and examples checked | CLI 0.172.0-alpha.2 started. Authentication failed before inference. CLI 0.180.0 later installed the plugin from GitHub, including all 31 skills. No answer was generated. |
| [Claude Code](https://code.claude.com/docs/en/skills) | Project .claude/skills | Multiple, dedicated .claude/skills copies | CLI 2.1.355 on macOS loaded all 31 skills from the plugin installed from GitHub and answered with two of them. See the [trial](STATUS.md#three-way-trial-in-claude-code). Project copies were not run. |
| [OpenCode](https://opencode.ai/docs/skills/) | Project compatibility with .agents/skills | Multiple, shared .agents/skills copies | CLI 2.7.0 on macOS listed the skill after the README install. The first request after startup returned an empty list. Later sessions with a DeepSeek model opened all six skills that were named. See the [record](STATUS.md#three-way-trial-in-claude-code). |
| [Cursor](https://cursor.com/docs/context/skills) | Project .cursor/skills documented | CLI used shared .agents/skills | Client unavailable. Actual shared-path lookup unconfirmed. |
| Other agents | Common schema only | Unverified | Unverified |

The [Codex authentication guide](https://developers.openai.com/codex/auth/)
describes automatic token refresh for ChatGPT sessions. On this machine
login status reported ChatGPT, but ephemeral read-only execution with
both ordinary and isolated settings returned HTTP 401. The CLI reported
failed token refresh. No API key fallback was used. Answers so
far come from Claude Code and OpenCode.

## Toolchain versions

The strict suite ran offline in an Ubuntu 24.04 arm64 container on 2026-12-31.
Tools a row does not name were Python 3.12.3, GCC 13.3.0 and rustc 1.101.0.

| Tools | Result |
| --- | --- |
| Python 3.11.18, GCC and rustc 1.58.0 | Pass |
| Python 3.15.3 and Clang 18.1.3 | Pass |
| Python 3.10.22 | Fail. The tests use `enterContext`, added in 3.11. |
| rustc 1.57.0 | Fail. Captured format arguments arrived in 1.58. |

The documented minimums are therefore unchanged. CI repeats the two passing
combinations, with Python 3.11.0 for the minimum.

## Measured file sizes

The following counts use js-tiktoken 1.0.21 with o200k_base on UTF-8 text.
Each file is encoded separately. Description counts exclude the field name
and are already included in SKILL.md. Examples include code and fixtures.
The table excludes the standalone LICENSE notice.
The base column is the entire SKILL.md at 813da5d. Counts are tokenizer
measurements, not billed tokens or measurements of a client's prompt.

| Skill suffix | Description | SKILL.md | Decision guide | Examples | Base SKILL.md |
| --- | ---: | ---: | ---: | ---: | ---: |
| code-reading | 24 | 269 | 344 | 507 | 235 |
| codebase-understanding | 31 | 315 | 552 | 682 | 276 |
| building | 22 | 316 | 429 | 936 | 277 |
| system-design | 23 | 307 | 438 | 582 | 268 |
| debugging | 28 | 304 | 436 | 629 | 269 |
| optimization | 26 | 296 | 485 | 719 | 259 |
| reading-c | 24 | 367 | 690 | 826 | 330 |
| reading-rust | 23 | 368 | 695 | 570 | 308 |
| code-review | 31 | 319 | 422 | 461 | 281 |
| technical-research | 26 | 363 | 470 | 895 | 308 |
| learning | 25 | 282 | 381 | 504 | 244 |
| thinking | 24 | 278 | 446 | 493 | 243 |
| research | 28 | 293 | 388 | 642 | 244 |
| presenting | 47 | 353 | 451 | 984 | |
| talking | 48 | 347 | 476 | 1050 | |
| documenting | 49 | 367 | 518 | 805 | |
| writing | 52 | 345 | 431 | 889 | |
| algorithms | 50 | 321 | 565 | 799 | |
| api-design | 44 | 349 | 507 | 958 | |
| data-modeling | 50 | 353 | 510 | 937 | |
| security | 55 | 360 | 547 | 1006 | |
| testing | 49 | 365 | 482 | 1051 | |
| deciding | 51 | 333 | 468 | 822 | |
| planning | 44 | 330 | 467 | 902 | |
| first-principles | 50 | 324 | 587 | 833 | |
| analyzing | 49 | 341 | 415 | 1007 | |
| distributed-systems | 50 | 389 | 679 | 1089 | |
| durability | 48 | 350 | 565 | 1380 | |
| concurrency | 54 | 362 | 524 | 1103 | |
| memory | 53 | 362 | 548 | 1107 | |
| systems-programming | 49 | 357 | 543 | 982 | |
| Total | 1227 | 10385 | 15459 | 26150 | |

The base column covers the 13 skills that existed then. Their total was 3,542.

The descriptions together cost 1,227 tokens before client formatting. A client
that lists every installed skill pays that in each session, so install only
the ones you want if context is tight. An activated leaf adds 269 to 389 tokens
if the client reads the entire instruction file. For simple requests use only
the relevant rule. Read the decision guide for a boundary or an uncertain
premise, and open code only for a concrete trace or verification. No skill
requires loading every resource.

To reproduce, install the optional tokenizer outside the checkout and run
the following from the root. This tool is unnecessary for offline checks.

```sh
dir=$(mktemp -d)
npm install --prefix "$dir" --ignore-scripts js-tiktoken@1.0.21
NODE_PATH="$dir/node_modules" node <<'JS'
const enc = require("js-tiktoken").getEncoding("o200k_base")
const fs = require("node:fs")
const git = (...args) => require("node:child_process").execFileSync("git", args, {encoding:"utf8"})
const files = git("ls-files","skills").trim().split("\n")
const count = text => enc.encode(text).length
const size = file => count(fs.readFileSync(file, "utf8"))
for (const file of files.filter(f => f.endsWith("/SKILL.md"))) {
  const folder = require("node:path").dirname(file)
  const desc = fs.readFileSync(file, "utf8").split("\n")[2].slice(13)
  const examples = files.filter(f => f.startsWith(folder + "/examples/"))
  console.log(folder, count(desc), size(file), size(folder + "/references/decisions.md"),
    examples.reduce((n, f) => n + size(f), 0))
}
JS
```
