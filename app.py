import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path
from shiny import App, ui, render_plot


# Load data (path relative to this file)
DATA_PATH = Path(__file__).parent / "rsconnect-python" / "Global YouTube Statistics.csv"
df = pd.read_csv(DATA_PATH, encoding="latin1")

df["subscribers"] = pd.to_numeric(df["subscribers"], errors="coerce")
df_filtered = df[df["subscribers"] < 50_000_000].dropna(subset=["subscribers"])
df_filtered = df_filtered[np.isfinite(df_filtered["subscribers"])].copy()


app_ui = ui.page_fluid(
    ui.h2("YouTube subscribers histogram"),
    ui.input_slider("n", "Number of bins", 1, 100, 20),
    ui.output_plot("hist")
)


def server(input, output, session):
    @output
    @render_plot
    def hist():
        mass = df_filtered["subscribers"]
        fig, ax = plt.subplots()
        ax.hist(mass, bins=input.n(), density=True)
        ax.set_title("YouTube subscribers")
        ax.set_xlabel("Subscribers")
        ax.set_ylabel("Density")
        fig.tight_layout()
        return fig


app = App(app_ui, server)


    