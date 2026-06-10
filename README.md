# Maria for Resi

A starter project for simulating ground-based telescope observations with
[**maria**](https://thomaswmorris.com/maria/) — a Python package that simulates how
millimeter/submillimeter telescopes (like ALMA, APEX, AtLAST, or MUSTANG-2) observe the sky.

The Python environment is managed with [**pixi**](https://pixi.sh), so you get the exact
same setup on every computer with a single command.

## Setup

> **On Windows?** Do everything below inside a **WSL** (Windows Subsystem for
> Linux) terminal. If you don't have WSL yet, open PowerShell *as Administrator*
> and run `wsl --install`, then reboot — see Microsoft's
> [Install WSL](https://learn.microsoft.com/en-us/windows/wsl/install#install-wsl-command)
> guide. Open the **Ubuntu** terminal it installs and continue from step 1 there.

1. **Install pixi** (once per computer) — follow the short instructions at
   <https://pixi.sh/latest/#installation>.

2. **Install this project's environment** — open a terminal in this folder and run:

   ```bash
   pixi install
   ```

   This downloads Python, maria, and everything else into a local `.pixi/` folder.
   The first install takes a while (it downloads a large `torch` package).

## Try it out

Check that everything works by running the starter simulation:

```bash
pixi run example
```

If it succeeds it creates **`example_tod.png`** — open it to see your first simulation.

To explore maria's [tutorial notebooks](https://thomaswmorris.com/maria/) interactively,
launch JupyterLab:

```bash
pixi run lab
```

### …or use VSCode instead

Prefer notebooks inside VSCode? After `pixi install`:

1. Open this folder in VSCode and accept the prompt to install the recommended
   **Python** and **Jupyter** extensions.
2. Open a notebook (e.g. `mustang-nebula.ipynb`) and pick the kernel in the
   top-right — choose the **pixi `default`** environment (`.pixi/envs/default`).
   It's pre-selected for you, so usually there's nothing to change.

## Notes

- Works on **Apple-Silicon Macs**, **Linux**, and **Windows via WSL**.
- Older **Intel Macs are not supported** (the underlying `torch` package no longer
  ships builds for them).

# Links
- ATLAST website: https://www.atlast.uio.no/
- YouTube video on CMB: https://www.youtube.com/watch?v=3tCMd1ytvWg
- Link to a Seminar by Jonas: https://www.youtube.com/watch?v=Hcu7s3J6pm4
