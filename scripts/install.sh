#!/bin/bash
# YOSkills Installation Script
# Installs coding skills to Claude Code skills directory
# Supports: install, restore, remove, list, list-backups

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
CYAN='\033[0;36m'
NC='\033[0m' # No Color

# Script directory
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_DIR="$(dirname "$SCRIPT_DIR")"
SKILLS_DIR="$PROJECT_DIR/skills"
TARGET_NAME="${YOSKILLS_TARGET_NAME:-Claude Code}"
TARGET_SKILLS_DIR="${YOSKILLS_TARGET_DIR:-${CLAUDE_SKILLS_DIR:-$HOME/.claude/skills}}"
TARGET_SUPPORT_DIR="$TARGET_SKILLS_DIR/.yoskills"

# Skills metadata
declare -A SKILL_DESCRIPTIONS=(
    ["bug-fix-workflow"]="Systematic bug fixing from discovery to deployment"
    ["code-optimizer"]="Multi-dimensional code optimization (8 dimensions)"
    ["code-review-workflow"]="Automated code review with systematic analysis"
    ["code-standards-checker"]="Code standards and linting verification"
    ["feature-dev-workflow"]="Feature development from requirements to deployment"
)

declare -A SKILL_ALIASES=(
    ["bug-fix-workflow"]="bfw"
    ["code-optimizer"]="co"
    ["code-review-workflow"]="crw"
    ["code-standards-checker"]="csc"
    ["feature-dev-workflow"]="fdw"
)

declare -A SKILL_TRACKING=(
    ["bug-fix-workflow"]="✅ Yes"
    ["code-optimizer"]="✅ Yes"
    ["code-review-workflow"]="No"
    ["code-standards-checker"]="No"
    ["feature-dev-workflow"]="✅ Yes"
)

# Version file
VERSION_FILE="$PROJECT_DIR/.yoskills-version"
VERSION="1.0.0"

sync_support_bundle() {
    local tmp_support_dir
    tmp_support_dir="$(mktemp -d "$TARGET_SKILLS_DIR/.yoskills.tmp.XXXXXX")"
    mkdir -p "$tmp_support_dir/scripts" "$tmp_support_dir/templates" "$tmp_support_dir/schemas"

    local helper_file
    for helper_file in \
        task-tracker.sh task-tracker.py \
        project-scan.sh project-scan.py \
        review-prep.sh review-prep.py \
        optimizer-prep.sh optimizer-prep.py \
        render-task-summary.sh render-task-summary.py \
        task_tracker_lib.py; do
        if [ -f "$SCRIPT_DIR/$helper_file" ]; then
            cp "$SCRIPT_DIR/$helper_file" "$tmp_support_dir/scripts/$helper_file"
            case "$helper_file" in
                *.sh|*.py) chmod +x "$tmp_support_dir/scripts/$helper_file" ;;
            esac
        fi
    done

    if [ -d "$PROJECT_DIR/templates/task-tracking" ]; then
        cp -r "$PROJECT_DIR/templates/task-tracking" "$tmp_support_dir/templates/"
    fi

    if [ -d "$PROJECT_DIR/schemas" ]; then
        cp -r "$PROJECT_DIR/schemas/." "$tmp_support_dir/schemas/"
    fi

    rm -rf "$TARGET_SUPPORT_DIR"
    mv "$tmp_support_dir" "$TARGET_SUPPORT_DIR"
}

# Display help
show_help() {
    echo "YOSkills Installer v${VERSION}"
    echo ""
    echo "Usage: $0 [COMMAND] [ARGUMENTS]"
    echo ""
    echo "Commands:"
    echo "  install [skill]           Install skills to ${TARGET_NAME} skills directory"
    echo "                            If skill not specified, install all skills"
    echo "  restore <skill> <backup>  Restore specific skill from backup"
    echo "  restore <backup>          Restore all skills from backup"
    echo "                            Use 'list-backups' to see available backups"
    echo "  remove <skill>            Remove specific skill from ${TARGET_NAME} skills directory"
    echo "  list                      List all available skills with descriptions"
    echo "  list-backups              List all available backups"
    echo "  help                      Show this help message"
    echo ""
    echo "Skill aliases:"
    for skill in "${!SKILL_ALIASES[@]}"; do
        alias="${SKILL_ALIASES[$skill]}"
        description="${SKILL_DESCRIPTIONS[$skill]}"
        echo "    /skill $skill (or /skill $alias): $description"
    done
    echo ""
    echo "Examples:"
    echo "  $0 install                     # Install all skills"
    echo "  $0 install bug-fix-workflow    # Install specific skill"
    echo "  $0 restore code-optimizer 20260320_113437  # Restore specific skill from backup"
    echo "  $0 restore 20260320_113437     # Restore all skills from backup"
    echo "  $0 remove bug-fix-workflow     # Remove specific skill"
    echo "  $0 list                        # List all skills"
    echo "  $0 list-backups                # List all backups"
}

# List all available skills
list_skills() {
    echo -e "${BLUE}=================================${NC}"
    echo -e "${BLUE}   Available YOSkills${NC}"
    echo -e "${BLUE}=================================${NC}"
    echo ""

    # Get list of skills in skills directory
    local skills_list=()
    for skill_dir in "$SKILLS_DIR"/*/; do
        if [ -d "$skill_dir" ]; then
            skill_name=$(basename "$skill_dir")
            skills_list+=("$skill_name")
        fi
    done

    if [ ${#skills_list[@]} -eq 0 ]; then
        echo -e "${RED}No skills found in: $SKILLS_DIR${NC}"
        return 1
    fi

    # Display skills table
    printf "%-25s %-15s %-15s %s\n" "Skill" "Alias" "Tracking" "Description"
    printf "%-25s %-15s %-15s %s\n" "────" "────" "────────" "────────────────────"

    for skill in "${skills_list[@]}"; do
        alias="${SKILL_ALIASES[$skill]:-N/A}"
        tracking="${SKILL_TRACKING[$skill]:-No}"
        description="${SKILL_DESCRIPTIONS[$skill]:-No description available}"

        # Truncate description if too long
        if [ ${#description} -gt 50 ]; then
            description="${description:0:47}..."
        fi

        printf "%-25s %-15s %-15s %s\n" "$skill" "$alias" "$tracking" "$description"
    done

    echo ""
    echo -e "${GREEN}Total: ${#skills_list[@]} skills available${NC}"
}

# List all available backups
list_backups() {
    echo -e "${BLUE}=================================${NC}"
    echo -e "${BLUE}   Available Backups${NC}"
    echo -e "${BLUE}=================================${NC}"
    echo ""

    local BACKUPS=$(ls -d "$TARGET_SKILLS_DIR"/.backup_* 2>/dev/null || true)

    if [ -z "$BACKUPS" ]; then
        echo -e "${YELLOW}No backups found.${NC}"
        echo ""
        echo -e "${CYAN}Tips:${NC}"
        echo -e "  • Run '$0 install' to create initial backup"
        echo -e "  • Backups are automatically created before installation"
        return 0
    fi

    local backup_count=0

    for backup_dir in $BACKUPS; do
        backup_name=$(basename "$backup_dir" | sed 's/.backup_//')
        backup_date=$(echo "$backup_name" | awk -F_ '{print $1}' | sed 's/\(....\)\(..\)\(..\)/\1-\2-\3/')
        backup_time=$(echo "$backup_name" | awk -F_ '{print $2}' | sed 's/\(..\)\(..\)\(..\)/\1:\2:\3/')

        echo -e "${GREEN}[$backup_name]${NC} - $backup_date $backup_time"
        backup_count=$((backup_count + 1))

        # List skills in this backup
        for skill in "${!SKILL_DESCRIPTIONS[@]}"; do
            if [ -d "$backup_dir/$skill" ]; then
                echo -e "  ✓ $skill"
            fi
        done
        echo ""
    done

    echo -e "${GREEN}Total: $backup_count backup(s) found${NC}"
    echo ""
}

# Restore specific skill from backup
restore_skill() {
    local arg1="$1"
    local arg2="$2"
    local skill_name=""
    local backup_name=""

    if [ -n "$arg1" ] && [ -n "$arg2" ]; then
        skill_name="$arg1"
        backup_name="$arg2"
    elif [ -n "$arg1" ]; then
        backup_name="$arg1"
        skill_name="all"
    fi

    # Validate backup name
    if [ -z "$backup_name" ]; then
        echo -e "${RED}Error: Backup name required${NC}"
        echo ""
        echo "Available backups:"
        list_backups
        exit 1
    fi

    if [ ! -d "$TARGET_SKILLS_DIR/.backup_$backup_name" ]; then
        echo -e "${RED}Error: Backup not found: $backup_name${NC}"
        echo ""
        echo "Available backups:"
        list_backups
        exit 1
    fi

    # Validate skill name
    if [ -n "$skill_name" ] && [ "$skill_name" != "all" ]; then
        if [ ! -d "$TARGET_SKILLS_DIR/.backup_$backup_name/$skill_name" ]; then
            echo -e "${RED}Error: Backup does not contain '$skill_name'${NC}"
            echo ""
            echo "Available skills in backup $backup_name:"
            local BACKUP_DIR="$TARGET_SKILLS_DIR/.backup_$backup_name"
            for skill in "${!SKILL_DESCRIPTIONS[@]}"; do
                if [ -d "$BACKUP_DIR/$skill" ]; then
                    echo "  - $skill"
                fi
            done
            return 1
        fi
    fi

    # Create backup of current state before restoring
    echo -e "${BLUE}Creating backup of current skills...${NC}"
    CURRENT_BACKUP="$TARGET_SKILLS_DIR/.backup_before_restore_$(date +%Y%m%d_%H%M%S)"
    mkdir -p "$CURRENT_BACKUP"

    local skills_to_restore=()

    if [ -z "$skill_name" ] || [ "$skill_name" = "all" ]; then
        # Restore all skills
        for skill in "${!SKILL_DESCRIPTIONS[@]}"; do
            if [ -d "$TARGET_SKILLS_DIR/.backup_$backup_name/$skill" ]; then
                skills_to_restore+=("$skill")
            fi
        done
    else
        # Restore specific skill
        skills_to_restore+=("$skill_name")
    fi

    for skill in "${skills_to_restore[@]}"; do
        if [ -d "$TARGET_SKILLS_DIR/$skill" ]; then
            cp -r "$TARGET_SKILLS_DIR/$skill" "$CURRENT_BACKUP/"
            echo -e "  ${YELLOW}Backed up${NC} $skill"
        fi
    done
    if [ -d "$TARGET_SUPPORT_DIR" ]; then
        cp -r "$TARGET_SUPPORT_DIR" "$CURRENT_BACKUP/"
        echo -e "  ${YELLOW}Backed up${NC} .yoskills support bundle"
    fi
    echo -e "${GREEN}✓ Current state backed up to: $CURRENT_BACKUP${NC}"
    echo ""

    # Restore skills from backup
    echo -e "${BLUE}Restoring skills...${NC}"
    local RESTORED_COUNT=0

    for skill in "${skills_to_restore[@]}"; do
        rm -rf "$TARGET_SKILLS_DIR/$skill"
        if cp -r "$TARGET_SKILLS_DIR/.backup_$backup_name/$skill" "$TARGET_SKILLS_DIR/$skill"; then
            echo -e "  ${GREEN}✓${NC} $skill"
            ((RESTORED_COUNT++))
        else
            echo -e "  ${RED}✗${NC} $skill - restore failed"
        fi
    done
    if [ -d "$TARGET_SKILLS_DIR/.backup_$backup_name/.yoskills" ]; then
        rm -rf "$TARGET_SUPPORT_DIR"
        cp -r "$TARGET_SKILLS_DIR/.backup_$backup_name/.yoskills" "$TARGET_SUPPORT_DIR"
        echo -e "  ${GREEN}✓${NC} .yoskills support bundle"
    fi

    echo ""
    echo -e "${GREEN}✓ Restore complete! Restored $RESTORED_COUNT skill(s).${NC}"
    echo -e "${BLUE}Pre-restore backup: $CURRENT_BACKUP${NC}"
}

# Remove specific skill
remove_skill() {
    local skill_name="$1"

    if [ -z "$skill_name" ]; then
        echo -e "${RED}Error: Skill name required${NC}"
        echo ""
        echo "Use '$0 list' to see available skills"
        exit 1
    fi

    # Check if skill exists
    if [ ! -d "$TARGET_SKILLS_DIR/$skill_name" ]; then
        echo -e "${RED}Error: Skill not found: $skill_name${NC}"
        echo ""
        echo "Use '$0 list' to see available skills"
        exit 1
    fi

    echo -e "${BLUE}=================================${NC}"
    echo -e "${BLUE}   Remove Skill: $skill_name${NC}"
    echo -e "${BLUE}=================================${NC}"
    echo ""
    echo -ne "${YELLOW}This will remove: $skill_name${NC}"
    echo -ne "${YELLOW}Continue? [y/N] "
    read -r response
    if [[ ! "$response" =~ ^[Yy]$ ]]; then
        echo -e "${RED}Removal cancelled.${NC}"
        exit 0
    fi
    echo ""

    # Remove skill
    rm -rf "$TARGET_SKILLS_DIR/$skill_name"
    echo -e "${GREEN}✓ Skill removed: $skill_name${NC}"
}

# Install specific skill or all skills
install_skills() {
    local skill_name="$1"

    echo -e "${BLUE}=================================${NC}"
    echo -e "${BLUE}   YOSkills Installer v${VERSION}${NC}"
    echo -e "${BLUE}=================================${NC}"
    echo ""

    # Check if target skills directory exists
    if [ ! -d "$TARGET_SKILLS_DIR" ]; then
        echo -e "${YELLOW}⚠ ${TARGET_NAME} skills directory not found: $TARGET_SKILLS_DIR${NC}"
        echo -e "${YELLOW}Creating directory...${NC}"
        mkdir -p "$TARGET_SKILLS_DIR"
    fi

    # Check if skills directory exists
    if [ ! -d "$SKILLS_DIR" ]; then
        echo -e "${RED}✗ Skills directory not found: $SKILLS_DIR${NC}"
        echo -e "${RED}Please run this script from the yoskills project directory.${NC}"
        exit 1
    fi

    # Determine which skills to install
    local skills_to_install=()
    local not_found_skills=()

    if [ -z "$skill_name" ]; then
        # Install all skills
        for skill in "${!SKILL_DESCRIPTIONS[@]}"; do
            if [ -d "$SKILLS_DIR/$skill" ]; then
                skills_to_install+=("$skill")
            else
                not_found_skills+=("$skill")
            fi
        done
    else
        # Install specific skill
        if [ -d "$SKILLS_DIR/$skill_name" ]; then
            skills_to_install+=("$skill_name")
        else
            echo -e "${RED}✗ Skill not found in source: $skill_name${NC}"
            echo ""
            echo "Use '$0 list' to see available skills"
            exit 1
        fi
    fi

    if [ ${#skills_to_install[@]} -eq 0 ]; then
        echo -e "${RED}✗ No valid skills to install${NC}"
        exit 1
    fi

    if [ ${#not_found_skills[@]} -gt 0 ]; then
        echo -e "${YELLOW}⚠ Skills not found in source:${NC}"
        for skill in "${not_found_skills[@]}"; do
            echo -e "  ${YELLOW}✗${NC} $skill"
        done
        echo ""
    fi

    # Display what will be installed
    echo -e "${BLUE}Skills to be installed:${NC}"
    for skill in "${skills_to_install[@]}"; do
        description="${SKILL_DESCRIPTIONS[$skill]:-No description}"
        echo -e "  ${GREEN}✓${NC} $skill - $description"
    done
    echo ""

    # Prompt for confirmation
    echo -e "${YELLOW}This will install ${#skills_to_install[@]} skill(s) to: $TARGET_SKILLS_DIR${NC}"
    echo -ne "${YELLOW}Continue? [y/N] "
    read -r response
    if [[ ! "$response" =~ ^[Yy]$ ]]; then
        echo -e "${RED}Installation cancelled.${NC}"
        exit 0
    fi
    echo ""

    # Create backup of existing skills
    echo -e "${BLUE}Creating backup of existing skills...${NC}"
    BACKUP_DIR="$TARGET_SKILLS_DIR/.backup_$(date +%Y%m%d_%H%M%S)"
    if ! mkdir -p "$BACKUP_DIR"; then
        echo -e "${RED}✗ Failed to create backup directory: $BACKUP_DIR${NC}"
        exit 1
    fi

    for skill in "${skills_to_install[@]}"; do
        if [ -d "$TARGET_SKILLS_DIR/$skill" ]; then
            echo -e "  ${YELLOW}Backing up${NC} $skill"
            if ! cp -r "$TARGET_SKILLS_DIR/$skill" "$BACKUP_DIR/"; then
                echo -e "${RED}✗ Failed to back up existing skill: $skill${NC}"
                exit 1
            fi
        fi
    done
    if [ -d "$TARGET_SUPPORT_DIR" ]; then
        echo -e "  ${YELLOW}Backing up${NC} .yoskills support bundle"
        if ! cp -r "$TARGET_SUPPORT_DIR" "$BACKUP_DIR/"; then
            echo -e "${RED}✗ Failed to back up support bundle${NC}"
            exit 1
        fi
    fi
    echo -e "${GREEN}✓ Backup created: $BACKUP_DIR${NC}"
    echo ""

    # Install skills
    echo -e "${BLUE}Installing skills...${NC}"
    local INSTALLED_COUNT=0
    local FAILED_COUNT=0

    for skill in "${skills_to_install[@]}"; do
        local SKILL_PATH="$SKILLS_DIR/$skill"

        # Remove existing skill
        if [ -d "$TARGET_SKILLS_DIR/$skill" ]; then
            rm -rf "$TARGET_SKILLS_DIR/$skill"
        fi

        # Copy skill
        if cp -r "$SKILL_PATH" "$TARGET_SKILLS_DIR/$skill"; then
            echo -e "  ${GREEN}✓${NC} $skill"
            ((INSTALLED_COUNT++))
        else
            echo -e "  ${RED}✗${NC} $skill - ${RED}copy failed${NC}"
            ((FAILED_COUNT++))
        fi
    done

    echo ""

    echo -e "${BLUE}Installing helper bundle...${NC}"
    if sync_support_bundle; then
        echo -e "  ${GREEN}✓${NC} .yoskills helper bundle"
    else
        echo -e "  ${RED}✗${NC} .yoskills helper bundle - copy failed"
        FAILED_COUNT=$((FAILED_COUNT + 1))
    fi

    echo ""

    # Copy SKILLS_INDEX.md if it exists in the source repository
    if [ -f "$SKILLS_DIR/SKILLS_INDEX.md" ]; then
        echo -e "${BLUE}Updating SKILLS_INDEX.md...${NC}"
            if cp "$SKILLS_DIR/SKILLS_INDEX.md" "$TARGET_SKILLS_DIR/SKILLS_INDEX.md"; then
            echo -e "  ${GREEN}✓${NC} SKILLS_INDEX.md"
            echo ""
        else
            echo -e "  ${RED}✗${NC} SKILLS_INDEX.md - copy failed"
            FAILED_COUNT=$((FAILED_COUNT + 1))
        fi
    fi

    # Write version file
    echo "$VERSION" > "$VERSION_FILE"
    echo "Installed: $(date -Iseconds)" >> "$VERSION_FILE"

    # Summary
    echo -e "${BLUE}=================================${NC}"
    echo -e "${BLUE}Installation Summary${NC}"
    echo -e "${BLUE}=================================${NC}"
    echo -e "Installed: ${GREEN}$INSTALLED_COUNT${NC} skill(s)"
    if [ $FAILED_COUNT -gt 0 ]; then
        echo -e "Failed:    ${RED}$FAILED_COUNT${NC} skill(s)"
    fi
    echo -e "Location:  $TARGET_SKILLS_DIR"
    echo -e "Backup:    $BACKUP_DIR"
    echo ""

    # Verification
    echo -e "${BLUE}Verifying installation...${NC}"
    local VERIFIED_COUNT=0
    for skill in "${skills_to_install[@]}"; do
        if [ -d "$TARGET_SKILLS_DIR/$skill" ] && [ -f "$TARGET_SKILLS_DIR/$skill/SKILL.md" ]; then
            ((VERIFIED_COUNT++))
        fi
    done

    local SUPPORT_VERIFIED=1
    local helper_file
    for helper_file in \
        task-tracker.sh task-tracker.py \
        project-scan.sh project-scan.py \
        review-prep.sh review-prep.py \
        optimizer-prep.sh optimizer-prep.py \
        render-task-summary.sh render-task-summary.py \
        task_tracker_lib.py; do
        if [ -f "$SCRIPT_DIR/$helper_file" ] && [ ! -f "$TARGET_SUPPORT_DIR/scripts/$helper_file" ]; then
            SUPPORT_VERIFIED=0
        fi
    done

    if [ $VERIFIED_COUNT -eq $INSTALLED_COUNT ] && [ $SUPPORT_VERIFIED -eq 1 ] && [ $FAILED_COUNT -eq 0 ]; then
        echo -e "${GREEN}✓ All skills verified!${NC}"
        echo ""
        echo -e "${GREEN}YOSkills installation complete! 🎉${NC}"
        echo ""
        echo -e "${BLUE}Installed skills:${NC}"
        for skill in "${skills_to_install[@]}"; do
            alias="${SKILL_ALIASES[$skill]:-N/A}"
            description="${SKILL_DESCRIPTIONS[$skill]:-}"
            echo -e "  • /skill $skill (or /skill $alias): $description"
        done
        echo ""
        echo -e "${BLUE}To restore from backup later:${NC}"
        echo -e "  $0 restore <skill> <backup_name>  # Restore specific skill"
        echo -e "  $0 restore <backup_name>          # Restore all skills"
        echo ""
        echo -e "${BLUE}Task tracker helper:${NC}"
        echo -e "  $TARGET_SUPPORT_DIR/scripts/task-tracker.sh path"
        echo -e "  $TARGET_SUPPORT_DIR/scripts/task-tracker.sh resume code-optimizer \"Refactor request pipeline\""
        echo -e "  $TARGET_SUPPORT_DIR/scripts/task-tracker.sh complete code-optimizer \"Optimization finished\""
        echo -e "${BLUE}Project scan helper:${NC}"
        echo -e "  $TARGET_SUPPORT_DIR/scripts/project-scan.sh --format json"
        echo -e "${BLUE}Review prep helper:${NC}"
        echo -e "  $TARGET_SUPPORT_DIR/scripts/review-prep.sh --format json"
        echo -e "${BLUE}Optimizer prep helper:${NC}"
        echo -e "  $TARGET_SUPPORT_DIR/scripts/optimizer-prep.sh --format json"
        echo -e "${BLUE}Task summary helper:${NC}"
        echo -e "  $TARGET_SUPPORT_DIR/scripts/render-task-summary.sh code-optimizer --format markdown"
        echo ""
        echo -e "See ${YELLOW}README.md${NC} and ${YELLOW}TASK_TRACKING.md${NC} for usage details."
        exit 0
    else
        echo -e "${RED}✗ Verification failed! Some skills may not be installed correctly.${NC}"
        echo -e "${YELLOW}You can restore from backup: $0 restore ${skills_to_install[0]} $(basename $BACKUP_DIR | sed 's/.backup_//')${NC}"
        exit 1
    fi
}

# Main command handling
COMMAND="${1:-install}"
ARG1="$2"
ARG2="$3"

case "$COMMAND" in
    install)
        install_skills "$ARG1"
        ;;
    restore)
        restore_skill "$ARG1" "$ARG2"
        ;;
    remove)
        remove_skill "$ARG1"
        ;;
    list)
        list_skills
        ;;
    list-backups)
        list_backups
        ;;
    help|--help|-h)
        show_help
        ;;
    *)
        echo -e "${RED}Unknown command: $COMMAND${NC}"
        echo ""
        show_help
        exit 1
        ;;
esac
