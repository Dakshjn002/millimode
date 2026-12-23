#!/bin/sh
# Copies skills/millimode/SKILL.md (the one source of truth) into the rule file
# every other AI tool reads. Run after editing SKILL.md; CI fails if you forget.
set -e
cd "$(dirname "$0")/.."
SRC=skills/millimode/SKILL.md
REPO=https://github.com/Dakshjn002/millimode/blob/main/skills/millimode
# Body without the YAML front matter, reference links made absolute.
body() { awk 'n>=2{print} /^---$/{n++}' "$SRC" | sed "s#](references/#](${REPO}/references/#g"; }

body > AGENTS.md
body > .github/copilot-instructions.md
mkdir -p .clinerules .windsurf/rules .cursor/rules .kiro/steering .agents/rules
body > .clinerules/millimode.md
body > .agents/rules/millimode.md
{ printf -- '---\ntrigger: always_on\n---\n\n'; body; } > .windsurf/rules/millimode.md
{ printf -- '---\ndescription: Millimode, the 1 Million User Skill. Build every feature for a million different users.\nglobs:\nalwaysApply: true\n---\n\n'; body; } > .cursor/rules/millimode.mdc
{ printf -- '---\ntitle: Millimode, the 1 Million User Skill\ninclusion: always\n---\n\n'; body; } > .kiro/steering/millimode.md
