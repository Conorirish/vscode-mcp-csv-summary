### TL;DR
- Give VS Code a read-only MCP tool that summarizes a bundled CSV.
- Use stdio to launch the local server.
- Return counts and column names, not raw rows.
- Validate tool discovery and invocation with the Python smoke client.

## Add a CSV summary tool to VS Code

When an agent needs to know whether a CSV is ready for analysis, a row count and column list can be enough. The server exposes one tool and opens only the bundled fixture. It does not accept file paths, issue network requests, or modify records.

Install Python 3.10+ and create the environment from the repository root on macOS/Linux:

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python smoke.py
```

## Connect the workspace

Review the source and copy `mcp.example.json` to `.vscode/mcp.json`. The configuration follows the [VS Code workspace MCP schema](https://code.visualstudio.com/docs/agents/reference/mcp-configuration). On Windows, change the executable to `${workspaceFolder}/.venv/Scripts/python.exe`. Start the server through VS Code's MCP controls and ask the agent to call `summarize_sample`.

The smoke client checks the protocol directly; it does not launch or validate the VS Code interface.

## Keep browser verification outside the CSV tool

If an upstream browser workflow encounters a CAPTCHA, stop that workflow and report the checkpoint to the operator. The CSV tool only summarizes the bundled file. CapSolver can be evaluated separately for authorized QA on a site you own or administer; it is not configured or called by this MCP server.

## FAQ

### Q: Does the server need an API key?

No. The local server does not use external services.

### Q: Can the client request arbitrary files?

No. The tool has no path argument.

### Q: Does the summary include full records?

No. It returns column names, row count, and the number of blank cells.

### Q: Can this run over HTTP?

This example only configures stdio.

### Q: Is the sample personal data?

No. It uses synthetic product inventory.

### Q: What if the editor cannot start it?

Check that the configured Python executable exists and run the smoke client first.
