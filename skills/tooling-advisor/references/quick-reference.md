# Quick Reference

Read this when the user wants a one-page command cheatsheet for sf CLI or VS Code keyboard shortcuts.

## Essential CLI Commands

```bash
# Org Management
sf org list
sf org display -o <alias>
sf org open -o <alias>

# Data
sf data query -q "<soql>"
sf data import tree -p <plan-file>
sf data export tree -q "<soql>" -o

# Metadata
sf project deploy start -d <directory>
sf project retrieve start -m <metadata-type>

# Apex
sf apex run -f <file>
sf apex run test -n <test-class>
```

## VS Code Shortcuts

```
Ctrl+Shift+P     Command palette
Ctrl+Shift+D     Deploy current file
Ctrl+Shift+R     Retrieve from org
Ctrl+Shift+T     Run Apex tests
```
