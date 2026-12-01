Auto-fix Sonarqube issues by fetching bug data and applying intelligent code fixes

Arguments: $ARGUMENTS (format: <service-name> [--branch <name>] [--severity BLOCKER|HIGH|MEDIUM|LOW|INFO] [--quality SECURITY|RELIABILITY|MAINTAINABILITY] [--max-issues N] [--dry-run])

## Instructions

1. parse arguments from: $ARGUMENTS
   - If no service name, ask the user
   - Default severity: BLOCKER, HIGH (impact severity)
   - Default quality: SECURITY, RELIABILITY
   - Default max-issues: 10

2. Ask the user:
   - Which branch to fix?
   - What severity level to target?
   - Confirm if they want auto fix (not just scan)

3. Rune the fix scanner to get issue data: python .claude/tools/sonar_agent.py fix <service> --severity <levels> --quality <qualities> --max-issues <N> [--branch <name>]

4. Parse the json output between ---FIX_DATA_START--- and ---FIX_DATA_END---

5. For each issue in the fix data:
   a. Locate the file locally in the workspace
   b. Read the file content around the issue line
   c. Understand the rule and fix guidance
   d. Apply the minimal fix needed
   e. Show the user what was changed

6. After all fix applied:
   - Show summary of changes
   - Suggest running build/test to verify

## Fix Strategy by Rule Type

### Quick Fixes to apply directly
    - java:S125 -- Remove commented-out code blocks
    - java:S1128 -- Remove unused imports

### Refactoring Fixes (with context)
    - java:S1192 -- Extract duplicated string literals to constants

## Safety Rules
    - ALWAYS show the fix plan before applying
    - NEVER modify files without user seeing the change
    - NEVER commit automatically
    - Verify compilation if possible after fixes
    - If a fix is uncertain, flag out for manual review