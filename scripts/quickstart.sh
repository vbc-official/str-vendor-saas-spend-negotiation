#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="391"
SKILL_SLUG="str-vendor-saas-spend-negotiation"
REPO_URL="https://github.com/vbc-official/str-vendor-saas-spend-negotiation.git"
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
  printf '  - %s: %s\n' "Credit Card & AP Ledger" "Trailing 12 months of all software, cloud, and recurring vendor charges."
  printf '  - %s: %s\n' "Contract & Renewal Dates" "MSA/Order Form end dates, auto-renewal notice periods (30/60/90 days), and uplift caps."
  printf '  - %s: %s\n' "Seat Utilization Logs" "SSO/Okta or admin console last-login data showing active vs dormant seats."
  printf '  - %s: %s\n' "Alternative Quotes" "Benchmark pricing or competing vendor quotes for top 10 spend items."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Master SaaS & Vendor Spend Inventory ranked by annual cost"
  printf '%s\n' "2. [ ] Seat utilization and tool consolidation savings worksheet"
  printf '%s\n' "3. [ ] Renewal calendar with 60/90-day opt-out alert dates"
  printf '%s\n' "4. [ ] Vendor negotiation playbook and realized savings tracker"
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
