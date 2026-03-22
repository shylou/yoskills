#!/bin/bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_DIR="$(dirname "$SCRIPT_DIR")"
TEMPLATES_DIR="$PROJECT_DIR/templates/task-tracking"

declare -A SKILL_ALIASES=(
    ["bug-fix-workflow"]="bfw"
    ["code-optimizer"]="co"
    ["feature-dev-workflow"]="fdw"
)

declare -A SKILL_TEMPLATES=(
    ["bug-fix-workflow"]="bug-fix-workflow.md"
    ["code-optimizer"]="code-optimizer.md"
    ["feature-dev-workflow"]="feature-dev-workflow.md"
)

show_help() {
    cat <<'EOF'
YOSkills Task Tracker

Usage:
  ./scripts/task-tracker.sh init <skill> [summary]
  ./scripts/task-tracker.sh resume <skill> [summary]
  ./scripts/task-tracker.sh complete <skill> [note]
  ./scripts/task-tracker.sh latest <skill>
  ./scripts/task-tracker.sh list [skill]
  ./scripts/task-tracker.sh path
  ./scripts/task-tracker.sh help

Supported skills:
  bug-fix-workflow
  code-optimizer
  feature-dev-workflow
EOF
}

error() {
    echo "Error: $*" >&2
    exit 1
}

sanitize_token() {
    printf '%s' "$1" | tr '/[:space:]' '-' | tr -cd '[:alnum:]_.-'
}

require_supported_skill() {
    local skill_name="$1"
    if [ -z "${SKILL_ALIASES[$skill_name]:-}" ]; then
        error "Unsupported skill: $skill_name"
    fi
}

get_git_root() {
    git rev-parse --show-toplevel 2>/dev/null || pwd
}

get_branch_name() {
    git branch --show-current 2>/dev/null || true
}

get_tasks_dir() {
    local root
    root="$(get_git_root)"
    local encoded_root
    encoded_root="$(printf '%s' "$root" | sed 's#/#-#g')"
    printf '%s/.claude/projects/%s/memory/tasks' "$HOME" "$encoded_root"
}

get_project_name() {
    local root
    root="$(get_git_root)"
    basename "$root"
}

append_change_log() {
    local file_path="$1"
    local note="$2"
    local created_ts
    created_ts="$(date '+%F %H:%M')"

    {
        printf '\n### %s\n' "$created_ts"
        printf -- '- %s\n' "$note"
    } >> "$file_path"
}

render_template() {
    local template_path="$1"
    local output_path="$2"
    local project_name="$3"
    local branch_name="$4"
    local summary="$5"

    local created_date
    created_date="$(date +%F)"
    local created_ts
    created_ts="$(date '+%F %H:%M')"

    sed \
        -e "s/{PROJECT_NAME}/$project_name/g" \
        -e "s/{BRANCH}/$branch_name/g" \
        -e "s/{YYYY-MM-DD}/$created_date/g" \
        -e "s/{YYYY-MM-DD HH:MM}/$created_ts/g" \
        -e "s/{DATE}/$created_date/g" \
        -e "s/{BUG_SUMMARY}/$summary/g" \
        -e "s/{OPTIMIZATION_GOAL}/$summary/g" \
        -e "s/{FEATURE_SUMMARY}/$summary/g" \
        -e "s/{FEATURE_SUMMARY}/$summary/g" \
        -e "s/{ACCEPTANCE_CRITERION_1}/Define acceptance criterion 1/g" \
        -e "s/{ACCEPTANCE_CRITERION_2}/Define acceptance criterion 2/g" \
        -e "s/{FILES}/TBD/g" \
        -e "s/{PERFORMANCE | READABILITY | MAINTAINABILITY | SECURITY | LOGGING | CLEANUP | STANDARDS}/TBD/g" \
        -e "s/{NOTES}/TBD/g" \
        "$template_path" > "$output_path"
}

init_task() {
    local skill_name="${1:-}"
    local summary="${2:-New task}"

    require_supported_skill "$skill_name"

    local alias_name="${SKILL_ALIASES[$skill_name]}"
    local template_name="${SKILL_TEMPLATES[$skill_name]}"
    local template_path="$TEMPLATES_DIR/$template_name"
    [ -f "$template_path" ] || error "Template not found: $template_path"

    local tasks_dir
    tasks_dir="$(get_tasks_dir)"
    mkdir -p "$tasks_dir"

    local project_name
    project_name="$(sanitize_token "$(get_project_name)")"
    local branch_name
    branch_name="$(sanitize_token "$(get_branch_name)")"
    if [ -z "$branch_name" ]; then
        branch_name="main"
    fi

    local date_token
    date_token="$(date +%Y%m%d)"
    local filename="${alias_name}_${project_name}_${branch_name}_${date_token}.md"
    local output_path="$tasks_dir/$filename"

    if [ -e "$output_path" ]; then
        echo "$output_path"
        return 0
    fi

    render_template "$template_path" "$output_path" "$project_name" "$branch_name" "$summary"

    echo "$output_path"
}

complete_task() {
    local skill_name="${1:-}"
    local note="${2:-Task completed}"
    require_supported_skill "$skill_name"

    local latest
    latest="$(latest_task "$skill_name")" || error "No existing task found for $skill_name"

    if rg -q '^\- \*\*Status\*\*: ✅ Completed$' "$latest"; then
        echo "$latest"
        return 0
    fi

    perl -0pi -e 's/^\- \*\*Status\*\*: 🔄 In Progress$/- **Status**: ✅ Completed/m; s/^\- \*\*Status\*\*: ⏸️ Paused$/- **Status**: ✅ Completed/m' "$latest"
    append_change_log "$latest" "✅ $note"
    echo "$latest"
}

resume_task() {
    local skill_name="${1:-}"
    local summary="${2:-Resumed task}"
    require_supported_skill "$skill_name"

    local existing=""
    if existing="$(latest_task "$skill_name" 2>/dev/null)"; then
        echo "$existing"
        return 0
    fi

    init_task "$skill_name" "$summary"
}

latest_task() {
    local skill_name="${1:-}"
    require_supported_skill "$skill_name"

    local alias_name="${SKILL_ALIASES[$skill_name]}"
    local tasks_dir
    tasks_dir="$(get_tasks_dir)"
    [ -d "$tasks_dir" ] || exit 1

    local project_name
    project_name="$(sanitize_token "$(get_project_name)")"
    local branch_name
    branch_name="$(sanitize_token "$(get_branch_name)")"
    if [ -z "$branch_name" ]; then
        branch_name="main"
    fi

    local latest
    latest="$(find "$tasks_dir" -maxdepth 1 -type f -name "${alias_name}_${project_name}_${branch_name}_*.md" | sort | tail -n 1)"
    [ -n "$latest" ] || exit 1
    echo "$latest"
}

list_tasks() {
    local skill_name="${1:-}"
    local tasks_dir
    tasks_dir="$(get_tasks_dir)"
    [ -d "$tasks_dir" ] || exit 0

    if [ -n "$skill_name" ]; then
        require_supported_skill "$skill_name"
        local alias_name="${SKILL_ALIASES[$skill_name]}"
        find "$tasks_dir" -maxdepth 1 -type f -name "${alias_name}_*.md" | sort
    else
        find "$tasks_dir" -maxdepth 1 -type f -name "*.md" | sort
    fi
}

command="${1:-help}"
case "$command" in
    init)
        shift
        init_task "${1:-}" "${2:-New task}"
        ;;
    resume)
        shift
        resume_task "${1:-}" "${2:-Resumed task}"
        ;;
    complete)
        shift
        complete_task "${1:-}" "${2:-Task completed}"
        ;;
    latest)
        shift
        latest_task "${1:-}"
        ;;
    list)
        shift
        list_tasks "${1:-}"
        ;;
    path)
        get_tasks_dir
        ;;
    help|--help|-h)
        show_help
        ;;
    *)
        error "Unknown command: $command"
        ;;
esac
