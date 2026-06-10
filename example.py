"""A first maria simulation — run this to check that everything is set up.

Run it with:

    pixi run example

If it finishes without errors and creates the file ``example_tod.png``,
your environment works and you are ready to start. 🎉

What it does: it simulates a (small) AtLAST-like camera observing the sky from
Cerro Chajnantor in Chile with a short "stare" scan, then plots the
"time-ordered data" (TOD) — the signal each detector records over time.

maria documentation (lots of tutorials): https://thomaswmorris.com/maria/
"""

import matplotlib

# Use a non-interactive backend so the script also works on servers / WSL
# without a display. We save the figure to a file instead of opening a window.
matplotlib.use("Agg")
import matplotlib.pyplot as plt

import maria
from maria import Simulation

print(f"maria version: {maria.__version__}")

# Build a small, ready-made simulation.
#   instrument: a mini AtLAST-style camera        (see maria.all_instruments)
#   site:       Cerro Chajnantor in Chile         (see maria.all_sites)
#   plans:      a short ~5-second "stare" scan     (see maria.all_plans)
# Try printing those lists, e.g. print(maria.all_instruments), to discover more options.
sim = Simulation(
    instrument="atlast/AtLAST-SZ_mini",
    site="cerro_chajnantor",
    plans="five_second_stare",
)

# Run the simulation. It returns a list with one TOD per observing plan;
# we asked for a single plan, so we take the first (and only) entry.
tods = sim.run()
tod = tods[0]
print(tod)

# Plot the time-ordered data and save it to an image file.
tod.plot()
plt.savefig("example_tod.png", dpi=150, bbox_inches="tight")

print("Done! Open example_tod.png to see your first maria simulation.")
