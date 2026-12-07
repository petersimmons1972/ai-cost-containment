#!/usr/bin/env bash
set -euo pipefail

# -----------------------------------------------------------------------------
# AI Cost Containment Starter Kit — Setup
# Patches configuration files to match your project and budget.
# No dependencies beyond standard Unix tools.
# -----------------------------------------------------------------------------

AGENTS_MD="$(dirname "$0")/AGENTS.md"

# --- Verify prerequisites ----------------------------------------------------

if [ ! -f "$AGENTS_MD" ]; then
    echo "Error: AGENTS.md not found at $AGENTS_MD"
    echo "Run this script from the repository root."
    exit 1
fi

# --- Collect configuration ---------------------------------------------------

echo ""
echo "AI Cost Containment Starter Kit"
echo "--------------------------------"
echo ""

read -rp "Monthly AI compute budget per run? (default: 5): \$" BUDGET_INPUT
BUDGET="${BUDGET_INPUT:-5}"

# Strip any leading $ the user might type
BUDGET="${BUDGET#\$}"

# Validate: must be a positive number
if ! echo "$BUDGET" | grep -qE '^[0-9]+(\.[0-9]+)?$'; then
    echo "Error: Budget must be a number (e.g. 5 or 10.50)"
    exit 1
fi

read -rp "Project name? (default: my-project): " PROJECT_INPUT
PROJECT="${PROJECT_INPUT:-my-project}"

echo ""

# --- Patch AGENTS.md ---------------------------------------------------------

# Replace the default $5 budget threshold with the user's value.
# The pattern targets the specific line in the Wake-the-Founder section.
if sed --version 2>/dev/null | grep -q GNU; then
    # GNU sed (Linux)
    sed -i "s/Compute cost exceeds \\\$5 per run/Compute cost exceeds \$$BUDGET per run/g" "$AGENTS_MD"
    sed -i "s/> \\\$5 compute/> \$$BUDGET compute/g" "$AGENTS_MD"
else
    # BSD sed (macOS)
    sed -i '' "s/Compute cost exceeds \\\$5 per run/Compute cost exceeds \$$BUDGET per run/g" "$AGENTS_MD"
    sed -i '' "s/> \\\$5 compute/> \$$BUDGET compute/g" "$AGENTS_MD"
fi

# --- Summary -----------------------------------------------------------------

echo "Configuration complete."
echo ""
echo "  Budget threshold set to \$$BUDGET per run"
echo "  Project name: $PROJECT"
echo "  Idle timeout: 30 minutes (edit IDLE_TIMEOUT_SECONDS to change)"
echo "  Default model: haiku (cheapest; upgrade per-task as needed)"
echo "  Destructive commands blocked in settings.json"
echo ""
echo "You're ready. Add AGENTS.md to your project root (no CLAUDE.md is needed)."
echo "Full documentation: https://petersimmons1972.github.io/ai-cost-containment/"
echo ""
