# P2P PLC CNC Toolpath Studio

Local planning front end for translating CAD dimensions into a profile or rectangular-pocket G-code path. It is intentionally an offline planner and does not connect to the PLC.

## Run locally

From the project folder, run:

```powershell
python -m http.server 8080
```

Then open `http://localhost:8080` in a browser.

## Workflow

1. Enter the CAD part width, height, depth, corner radius and work origin.
2. Enter the PLC model, rack, slot, IP address, all five axis travel limits, and the PLC addresses provided by the PLC engineer.
3. Use **Validate configuration for dry run**. It checks input completeness and minimum/maximum limits locally; it does not make a PLC connection or enable motion.
4. Specify the tooling and machining parameters.
5. Generate the path, visually inspect its offset from the part outline, and review the generated G-code.
6. Export only after verifying the CNC controller setup, clamps, tool offsets and dry run.
