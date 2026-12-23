#!/bin/sh
# Millimode: SessionStart hook. Puts the 1 Million User Skill in context for every session.
echo "MILLIMODE ACTIVE: the 1 Million User Skill. Deep checklists: ${CLAUDE_PLUGIN_ROOT}/skills/millimode/references/"
cat "${CLAUDE_PLUGIN_ROOT}/skills/millimode/SKILL.md"
