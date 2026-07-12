<div align="center">

# `msfvenom`

### Msfvenom

_Generate, encode, and template Metasploit payloads (shellcode, executables, scripts) for exploitation, lateral movement, and shellcode embedding._

[![MITRE ATT&CK](https://img.shields.io/static/v1?label=MITRE+ATT%26CK&message=Resource+Development&color=6a4c93&style=for-the-badge)](https://attack.mitre.org/tactics/TA0042/) ![approval](https://img.shields.io/static/v1?label=approval&message=required&color=critical&style=for-the-badge) ![root](https://img.shields.io/static/v1?label=root&message=never&color=success&style=for-the-badge)

</div>

---

## Overview

Generate standalone payloads using Metasploit's msfvenom. Supports reverse/bind
shells, staged payloads, encoded shellcode for buffer overflows, executable
template injection, and shellcode in many source-code languages (C, Python,
Ruby, PowerShell, VBA, JS, etc.).

## At a Glance

| Property | Value |
| :--- | :--- |
| **MITRE ATT&CK Tactic** | [Resource Development](https://attack.mitre.org/tactics/TA0042/) (`TA0042`) |
| **Requires Approval** | Yes |
| **Requires Root** | Never |
| **Install Timeout** | `900s` |

## Installation

<details open>
<summary><b>&nbsp;Install</b></summary>

```bash
sudo apt-get update && sudo apt-get install -y metasploit-framework
```

</details>

<details>
<summary><b>&nbsp;Verify installation</b></summary>

```bash
command -v msfvenom >/dev/null 2>&1
```

</details>

<details>
<summary><b>&nbsp;Uninstall</b></summary>

```bash
sudo apt-get remove -y metasploit-framework
```

</details>

<details>
<summary><b>&nbsp;Optional dependencies</b></summary>

**metasploit-framework**

```bash
sudo apt-get install -y metasploit-framework
```

</details>

> [!NOTE]
> Installing metasploit-framework (~580 MB). This may take several minutes.

## Documentation

| File | Contents |
| :--- | :--- |
| [`SKILL.md`](SKILL.md) | Parameter reference, returns, examples, edge cases |
| [`INSTALL.md`](INSTALL.md) | Install / uninstall pipeline |
| [`handler.py`](handler.py) | Python implementation |

---

<div align="center">

<sub>Part of the <b>OpenWar</b> <code>skills/tools</code> collection</sub>

</div>
