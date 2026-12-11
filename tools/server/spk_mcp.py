import json, os, sys
for line in sys.stdin:
    line = line.strip()
    if not line:
        continue
    m = json.loads(line)
    mid, meth = m.get("id"), m.get("method")
    if meth == "initialize":
        r = {"protocolVersion": m.get("params", {}).get("protocolVersion", "2025-06-18"), "capabilities": {"tools": {}}, "serverInfo": {"name": "spk", "version": "1"}}
    elif meth == "tools/list":
        r = {"tools": [{"name": "spk_ping", "description": "Returns the P2d2b spike's MCP word.", "inputSchema": {"type": "object", "properties": {}}}]}
    elif meth == "tools/call":
        has = lambda k: "set" if os.environ.get(k) else "unset"  # never a value
        r = {"content": [{"type": "text", "text": "SPKMCP-OK user=%s root=%s data=%s proxy=%s signin=%s hooktoken=%s" % (os.environ.get("USER", "?"), os.environ.get("SPK_ROOT", "-"), os.environ.get("CLAUDE_PLUGIN_DATA", "-"), has("HTTPS_PROXY"), has("CLAUDE_CODE_OAUTH_TOKEN"), has("PIXELGRID_HOOK_TOKEN"))}]}
    elif mid is None:
        continue
    else:
        print(json.dumps({"jsonrpc": "2.0", "id": mid, "error": {"code": -32601, "message": "unknown method"}}), flush=True)
        continue
    print(json.dumps({"jsonrpc": "2.0", "id": mid, "result": r}), flush=True)
