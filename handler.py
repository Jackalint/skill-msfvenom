import base64
import shlex
import subprocess

from modules.log_bridge import log_error, log_info, log_warn


# Output formats whose content is binary and unsafe to decode as UTF-8 text.
_BINARY_FORMATS = {
    "raw", "elf", "elf-so", "exe", "exe-only", "exe-service", "exe-small",
    "dll", "macho", "msi", "msi-nouac", "jar", "war", "apk",
}


def handle_msfvenom(args):
    payload = args.get("payload", "")
    lhost = args.get("lhost", "")
    lport = args.get("lport", "")
    fmt = args.get("format", "raw")
    output = args.get("output", "")
    encoder = args.get("encoder", "")
    iterations = args.get("iterations", 1)
    platform = args.get("platform", "")
    arch = args.get("arch", "")
    bad_chars = args.get("bad_chars", "")
    template = args.get("template", "")
    nopsled = args.get("nopsled", "")
    space = args.get("space", "")
    encoder_space = args.get("encoder_space", "")
    smallest = bool(args.get("smallest", False))
    keep = bool(args.get("keep", False))
    var_name = args.get("var_name", "")
    add_code = args.get("add_code", "")
    payload_options = args.get("payload_options", "")
    list_mode = args.get("list", "")
    try:
        timeout = int(args.get("timeout", 120))
    except (TypeError, ValueError):
        return "Error: 'timeout' must be an integer (seconds)."
    try:
        iterations_int = int(iterations) if iterations not in ("", None) else 1
    except (TypeError, ValueError):
        return "Error: 'iterations' must be an integer."
    iterations = iterations_int

    # Listing mode is a discovery query — no payload required.
    if list_mode:
        cmd = ["msfvenom", "-l", str(list_mode)]
        try:
            result = subprocess.run(
                cmd, shell=False, capture_output=True, text=True, timeout=timeout
            )
            if result.returncode != 0:
                err = result.stderr.strip() or result.stdout.strip()
                return f"Error listing {list_mode}: {err}"
            out = result.stdout.strip()
            truncated = ""
            if len(out) > 8000:
                out = out[:8000]
                truncated = "\n... [output truncated]"
            return out + truncated
        except subprocess.TimeoutExpired:
            return f"Error: msfvenom -l {list_mode} timed out after {timeout}s."
        except FileNotFoundError:
            return "Error: msfvenom not found. Install Metasploit Framework (sudo apt install -y metasploit-framework)."
        except Exception as e:
            log_error("msfvenom list failed", exception=e, extra={"list": list_mode})
            return f"Error running msfvenom: {e}"

    if not payload:
        return "Error: 'payload' parameter is required (or use 'list' for discovery)"

    cmd = ["msfvenom", "-p", payload]

    # LHOST/LPORT are payload-specific. Only append when supplied; reverse
    # payloads will fail with a clear msfvenom error if the user forgot.
    if lhost:
        cmd.append(f"LHOST={lhost}")
    if lport:
        cmd.append(f"LPORT={lport}")

    # Extra payload options as KEY=VALUE tokens.
    if payload_options:
        try:
            extra_tokens = shlex.split(str(payload_options))
        except ValueError as e:
            return f"Error parsing payload_options: {e}"
        for tok in extra_tokens:
            if "=" not in tok:
                return f"Error: payload_options entry '{tok}' is not KEY=VALUE"
            cmd.append(tok)

    cmd.extend(["-f", fmt])

    if output:
        cmd.extend(["-o", output])
    if encoder:
        cmd.extend(["-e", encoder, "-i", str(iterations)])
    elif iterations != 1:
        log_warn("msfvenom: 'iterations' ignored without 'encoder'", extra={"iterations": iterations})
    if platform:
        cmd.extend(["--platform", platform])
    if arch:
        cmd.extend(["--arch", arch])
    if bad_chars:
        cmd.extend(["-b", bad_chars])
    if template:
        cmd.extend(["-x", template])
        if keep:
            cmd.append("-k")
    elif keep:
        log_warn("msfvenom: 'keep' requires 'template'; flag ignored")
    if nopsled not in ("", None):
        cmd.extend(["-n", str(nopsled)])
    if space not in ("", None):
        cmd.extend(["-s", str(space)])
    if encoder_space not in ("", None):
        cmd.extend(["--encoder-space", str(encoder_space)])
    if smallest:
        cmd.append("--smallest")
    if var_name:
        cmd.extend(["-v", var_name])
    if add_code:
        cmd.extend(["-c", add_code])

    # Binary formats need binary capture; otherwise UTF-8 decode will corrupt
    # or raise. When the user didn't request a file, base64-encode the bytes.
    binary_no_file = (fmt in _BINARY_FORMATS) and not output

    try:
        result = subprocess.run(
            cmd,
            shell=False,
            capture_output=True,
            text=not binary_no_file,
            timeout=timeout,
        )
        if result.returncode != 0:
            if binary_no_file:
                err = (result.stderr or b"").decode("utf-8", errors="replace").strip()
            else:
                err = (result.stderr or "").strip() or (result.stdout or "").strip()
            return f"Error generating payload: {err}"

        log_info("msfvenom generated payload", extra={
            "payload": payload, "format": fmt, "output": output or "<stdout>",
            "encoder": encoder or "", "iterations": iterations,
        })

        if output:
            stdout_text = result.stdout if isinstance(result.stdout, str) else result.stdout.decode("utf-8", errors="replace")
            return f"Payload generated: {output}\n{stdout_text.strip()[:500]}"

        if binary_no_file:
            b64 = base64.b64encode(result.stdout or b"").decode("ascii")
            size = len(result.stdout or b"")
            truncated = ""
            if len(b64) > 8000:
                b64 = b64[:8000]
                truncated = "\n... [base64 truncated]"
            return f"Payload bytes (size={size}, base64):\n{b64}{truncated}"

        out = (result.stdout or "").strip()
        if len(out) > 8000:
            return out[:8000] + "\n... [output truncated]"
        return out
    except subprocess.TimeoutExpired:
        return f"Error: msfvenom timed out after {timeout}s (try raising 'timeout')."
    except FileNotFoundError:
        return "Error: msfvenom not found. Install Metasploit Framework (sudo apt install -y metasploit-framework)."
    except Exception as e:
        log_error("msfvenom handler failed", exception=e, extra={"payload": payload})
        return f"Error running msfvenom: {e}"
