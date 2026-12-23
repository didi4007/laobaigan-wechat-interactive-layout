#!/usr/bin/env bash
set -euo pipefail

REPO_URL="https://github.com/didi4007/laobaigan-wechat-interactive-layout.git"
SKILL_NAME="laobaigan-wechat-interactive-layout"
TARGET_DIR="${HOME}/.agents/skills/${SKILL_NAME}"

echo "==> Installing ${SKILL_NAME} to ${TARGET_DIR} ..."
mkdir -p "$(dirname "${TARGET_DIR}")"

if [ -d "${TARGET_DIR}/.git" ]; then
  echo "==> Existing git installation detected, pulling latest changes..."
  git -C "${TARGET_DIR}" pull --ff-only
else
  if [ -d "${TARGET_DIR}" ]; then
    BACKUP_DIR="${TARGET_DIR}.bak.$(date +%Y%m%d%H%M%S)"
    echo "==> Backing up existing folder to ${BACKUP_DIR}"
    mv "${TARGET_DIR}" "${BACKUP_DIR}"
  fi
  git clone --depth 1 "${REPO_URL}" "${TARGET_DIR}"
fi

chmod +x "${TARGET_DIR}/scripts/render_wechat_interactive.py" \
         "${TARGET_DIR}/scripts/lint_wechat_html.py" \
         "${TARGET_DIR}/install.sh"

echo ""
echo "==> Linking skill into detected agent directories..."
if [ -d "${HOME}/.claude" ]; then
  mkdir -p "${HOME}/.claude/skills"
  ln -sfn "${TARGET_DIR}" "${HOME}/.claude/skills/${SKILL_NAME}"
  echo "  [LINKED] ${HOME}/.claude/skills/${SKILL_NAME}"
fi

if [ -d "${HOME}/.codex" ]; then
  mkdir -p "${HOME}/.codex/skills"
  ln -sfn "${TARGET_DIR}" "${HOME}/.codex/skills/${SKILL_NAME}"
  echo "  [LINKED] ${HOME}/.codex/skills/${SKILL_NAME}"
fi

echo ""
echo "==> Checking runtime dependencies..."
if command -v python3 >/dev/null 2>&1; then
  echo "  [OK] python3: $(command -v python3) ($(python3 --version 2>&1))"
else
  echo "  [MISSING] python3 (please install Python 3)"
fi

echo ""
echo "✅ ${SKILL_NAME} installed successfully at: ${TARGET_DIR}"
