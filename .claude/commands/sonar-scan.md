Scan a Sonarqube project and display issues with metrics dashboard

Arguments: $ARGUMENTS (format: <service-name> [--branch <name>] [--severity BLOCKER|HIGH|MEDIUM|LOW|INFO] [--quality SECURITY|RELIABILITY|MAINTAINABILITY] [--output markdown])

## Instructions

1. Parse arguments from: $ARGUMENTS
   - If no service name given, ask the user which project to scan
   - Available projects: example-api

2. Rune the SOnarqube scanner: python .claude/tools/sonar_agent.py scan <service> [options]

3. Display results and suggest next actions:
   - to fix issues: /sonar-fix <service> --severity BLOCKER

## Examples
    - /sonar-scan example-api -- scan all issues
    - /sonar-scan example-api --severity BLOCKER HIGH --only critical issues
    - /sonar-scan example-api --branch release/1.0 --quality SECURITY

