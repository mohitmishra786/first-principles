# Installation and context

## What the tests establish

The [Agent Skills specification](https://agentskills.io/specification)
describes a leaf with frontmatter, instructions and optional resources.
All 13 leaves pass this project's narrower plain-scalar schema and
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
The matrix also selects all 13 together for four client targets and compares
the two resulting sets of 13 copies to the sources byte for byte. The second
command repeats this using the GitHub repository. Tests run in disposable
projects and use --copy. These checks do not exercise global installs, remote
client discovery or answer generation.

| Target | Documentation reviewed | Observed project installation | Runtime evidence |
| --- | --- | --- | --- |
| [Codex](https://developers.openai.com/codex/skills/) | Project .agents/skills and explicit invocation | Individual and multiple, resources and examples checked | CLI 0.172.0-alpha.2 started. Authentication failed before inference. |
| [Claude Code](https://code.claude.com/docs/en/skills) | Project .claude/skills | Multiple, dedicated .claude/skills copies | Client unavailable |
| [OpenCode](https://opencode.ai/docs/skills/) | Project compatibility with .agents/skills | Multiple, shared .agents/skills copies | CLI 2.7.0 on macOS listed the skill after the README install. The first request after startup returned an empty list. No answer was generated. |
| [Cursor](https://cursor.com/docs/context/skills) | Project .cursor/skills documented | CLI used shared .agents/skills | Client unavailable. Actual shared-path lookup unconfirmed. |
| Other agents | Common schema only | Unverified | Unverified |

The [Codex authentication guide](https://developers.openai.com/codex/auth/)
describes automatic token refresh for ChatGPT sessions. On this machine
login status reported ChatGPT, but ephemeral read-only execution with
both ordinary and isolated settings returned HTTP 401. The CLI reported
failed token refresh. An authenticated runtime is required for an actual
effectiveness trial. No API key fallback was used.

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
The base column is the entire SKILL.md at 813da5d. Numbers are tokenizer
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
| technical-research | 26 | 346 | 470 | 895 | 308 |
| learning | 25 | 282 | 381 | 504 | 244 |
| thinking | 24 | 278 | 446 | 493 | 243 |
| research | 28 | 278 | 388 | 642 | 244 |
| Total | 335 | 4045 | 6176 | 8446 | 3542 |

The descriptions together cost 335 tokens before client formatting.
An activated leaf adds 269–368 tokens if the client reads the entire
instruction file. All instruction files grew by 503 tokens combined,
mostly for targeted resource links. The Rust and C references are the
longest because ownership, destruction, pointer validity and storage need
distinct checks. Building has
the largest example set because its boundary tests are shipped. For
simple requests use only the relevant rule. Read the decision guide for
a boundary or an uncertain premise, and open code only for a concrete
trace or verification. No skill requires loading every resource.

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
    examples.reduce((n, f) => n + size(f), 0), count(git("show", "813da5d:" + file)))
}
JS
```
