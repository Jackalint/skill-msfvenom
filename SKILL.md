---
name: msfvenom
description: "Generate, encode, and template Metasploit payloads (shellcode, executables, scripts) for exploitation, lateral movement, and shellcode embedding."
requires: {}
requires_approval: true
requires_root: never
category: to-do
---

Generate standalone payloads using Metasploit's msfvenom. Supports reverse/bind
shells, staged payloads, encoded shellcode for buffer overflows, executable
template injection, and shellcode in many source-code languages (C, Python,
Ruby, PowerShell, VBA, JS, etc.).

Warning: artifacts produced by msfvenom are heavily signatured by AV/EDR. Use
encoders, custom templates, or `--smallest` as starting points; advanced
evasion typically needs further post-processing.

## Parameters
- `payload` (required, string) — payload name (e.g. "linux/x64/shell_reverse_tcp", "windows/x64/meterpreter/reverse_tcp", "cmd/unix/generic")
- `lhost` (optional, string) — listener IP for reverse payloads (omit for bind/exec payloads)
- `lport` (optional, integer) — listener port for reverse payloads
- `format` (optional, string, default: "raw") — output format: elf, exe, exe-only, dll, raw, c, python, powershell, psh, ps1, bash, vba, vbs, hta-psh, asp, aspx, jsp, jar, war, msi, hex, base64, etc. Use `list=formats` to enumerate.
- `output` (optional, string) — output file path; required for binary formats. If omitted for binary formats, content is returned base64-encoded.
- `encoder` (optional, string) — encoder (e.g. "x86/shikata_ga_nai")
- `iterations` (optional, integer, default: 1) — encoding iterations (requires `encoder`)
- `platform` (optional, string) — target platform (linux, windows, osx, android, ...)
- `arch` (optional, string) — target architecture (x64, x86, armle, mips, ...)
- `bad_chars` (optional, string) — bad characters to avoid (e.g. "\\x00\\x0a\\x0d")
- `template` (optional, string) — executable template to inject payload into (use with `keep`)
- `nopsled` (optional, integer) — prepend NOP sled of N bytes
- `space` (optional, integer) — maximum payload size in bytes
- `encoder_space` (optional, integer) — maximum encoded payload size in bytes
- `smallest` (optional, boolean, default: false) — generate the smallest possible payload using all available encoders
- `keep` (optional, boolean, default: false) — preserve template behavior and inject payload as a new thread (used with `template`)
- `var_name` (optional, string) — custom variable name for source-code output formats (c, python, powershell, etc.)
- `add_code` (optional, string) — path to additional shellcode file to include
- `payload_options` (optional, string) — extra `KEY=VALUE` payload options, space-separated (e.g. "EXITFUNC=thread RHOST=10.0.0.5 PrependFork=true")
- `list` (optional, string) — list available modules: "payloads", "encoders", "nops", "formats", "platforms", "all"
- `timeout` (optional, integer, default: 120) — subprocess timeout in seconds; raise for `smallest` or heavy iteration encoding

## Returns
Generated payload (text), base64-encoded bytes (binary formats without `output`),
or a status string referencing the saved file. Errors are returned as strings
beginning with "Error:".

## Notes
- Part of Metasploit Framework (`sudo apt install -y metasploit-framework` on Kali/Debian).
- Reverse TCP payloads: LHOST must be reachable from the target host.
- Bind TCP payloads (names containing "bind") need only LPORT.
- `cmd/unix/generic` and similar exec payloads need neither LHOST nor LPORT — pass `payload_options="CMD=..."` instead.
- Many payloads accept further options (EXITFUNC, AutoRunScript, PrependFork, RHOST, ...); pass via `payload_options`.
- For Windows targets, use format `exe` or `exe-only` with x64/x86 arch.
- Binary output without `output=` is returned base64-encoded to keep results safe through text channels.
