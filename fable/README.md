# fable - Unified Intelligent Execution Skill

**fable** is a single-entrypoint, runtime-independent intelligent execution Skill (`SKILL.md`) with modular internal references (`references/*.md`). It is the canonical user-facing Skill identity for this package.

Users activate **fable** once and describe the desired outcome. Fable autonomously handles intent understanding, reasoning, design/engineering workflow selection, capability discovery, proportional planning, optional delegation, verification, recovery, and concise reporting.

## What is included

```text
fable/
├── SKILL.md
├── README.md
├── verify_fable.py
├── references/                    # On-demand internal references (not separate skills)
└── modules/
    └── graphify/                  # Internal Graphify subsystem (vendored engine + wrappers)
        ├── engine/                # Upstream Graphify engine source + provenance/licenses
        ├── scripts/               # graphify_run.ps1/.cmd, graphify_probe.py
        ├── setup.ps1
        ├── requirements.txt
        └── .gitignore
```

## Install (OpenCode)

1. **Get the package**
   ```bash
   git clone https://github.com/kingboygaming/Improve-Agent.git
   ```

2. **Install the Skill directory**
   - Copy or link the `fable/` directory into your OpenCode skills directory as `fable`.
   - Common locations (adapt to your environment):
     - Windows: `%USERPROFILE%\.config\opencode\skills\fable`
     - macOS/Linux: `~/.config/opencode/skills/fable`
   - The installed folder must contain `SKILL.md`.

   Example (Windows PowerShell, junction/link):
   ```powershell
   New-Item -ItemType Junction -Path "$env:USERPROFILE\.config\opencode\skills\fable" -Target "<path-to-repo>\fable"
   ```
   Or copy the `fable/` folder instead of linking.

3. **(Recommended) Set up Graphify runtime (local, isolated)**
   Graphify engine source is already embedded inside FABLE. Install Python dependencies into a FABLE-local virtual environment:
   ```powershell
   # from the installed fable directory
   .\modules\graphify\setup.ps1
   ```
   - Creates `modules/graphify/.venv` (local to FABLE; do not commit).
   - Does not require global Python package installation.

4. **Verify Graphify readiness**
   ```powershell
   python .\modules\graphify\scripts\graphify_probe.py .
   ```
   Expected: `"ready": true`.

5. **Verify FABLE package**
   ```powershell
   python .\verify_fable.py
   ```

## Use

- Activate/select **`fable`** in OpenCode and describe the outcome you want.
- Fable selects internal capabilities automatically (design, engineering, QA, graph intelligence, delegation fallback, etc.) as needed.
- Graphify is used automatically for relevant codebase-analysis tasks when ready; Fable falls back to normal source inspection when Graphify is unavailable.

## Update

```bash
git pull
```
If Graphify dependencies changed, re-run:
```powershell
.\modules\graphify\setup.ps1
```

## Notes

- **Single user-facing skill:** `fable`. Graphify is an internal module, not a separate skill to install.
- **Portable:** runtime paths are resolved relative to the FABLE package; no machine-specific absolute path required.
- **No bundled venv:** `.venv` is created locally by setup and should not be committed.
- **Fallback:** if Graphify is unavailable/stale, Fable continues with targeted source inspection and reports the limitation.
- **Visual validation depends on live preview tools:** without browser/preview tools, UI checks are limited to source/tests/static evidence.
- **Licenses:** see `modules/graphify/THIRD_PARTY_NOTICES.md` and `modules/graphify/engine/` license/provenance files.
