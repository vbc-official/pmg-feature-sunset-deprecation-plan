#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="268"
SKILL_SLUG="pmg-feature-sunset-deprecation-plan"
REPO_URL="https://github.com/vbc-official/pmg-feature-sunset-deprecation-plan.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Feature & Maintenance Cost" "What is being sunset, why it is costly or obsolete, and what replaces it (if anything)."
  printf '  - %s: %s\n' "Active Usage & Revenue Exposure" "Count of active accounts/users in the last 90 days, API call volume, and total ARR tied to those accounts."
  printf '  - %s: %s\n' "Contractual / SLA Commitments" "Enterprise contract terms, API deprecation policies, or compliance data-retention obligations."
  printf '  - %s: %s\n' "Target Sunset Date" "Desired end-of-life (EOL) date and engineering cleanup timeline."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] 90-day usage and ARR exposure audit of affected accounts."
  printf '%s\n' "2. [ ] Step-by-step customer migration guide and data export path."
  printf '%s\n' "3. [ ] Phased deprecation timeline (Hide -> Announce -> Warn -> Soft Disable -> Hard Delete)."
  printf '%s\n' "4. [ ] Targeted email, in-app banner, and CS outreach scripts."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
