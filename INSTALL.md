---
tool: msfvenom
check: command -v msfvenom >/dev/null 2>&1
install: sudo apt-get update && sudo apt-get install -y metasploit-framework
uninstall: sudo apt-get remove -y metasploit-framework
gui: false
startup_message: "Installing metasploit-framework (~580 MB). This may take several minutes."
timeout: 900
dependencies:
  - tool: metasploit-framework
    check: which msfconsole >/dev/null 2>&1
    install: sudo apt-get install -y metasploit-framework
    uninstall: sudo apt-get remove -y metasploit-framework
---
