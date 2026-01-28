from flask.templating import _render
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path
from shiny import App, ui, render_plot
from shiny import render
from matplotlib import ticker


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
        ax.xaxis.set_major_locator(ticker.MaxNLocator(integer=True))
        ax.xaxis.set_major_formatter(ticker.FuncFormatter(lambda x, p: format(int(x), ',')))

                                   
        plt.xticks(rotation=45)
        plt.grid(True)
        return fig


app = App(app_ui, server)
from shiny import render

from shiny import render

@render.data_frame  
def YouTube_df():
    return df_filtered 
from shiny import ui

app_ui = ui.page_fluid(
    # إضافة تنسيق لإظهار الحدود بين الخلايا
    ui.tags.style("""
        .shiny-data-grid table, .shiny-data-grid th, .shiny-data-grid td {
            border: 1px solid #ddd !important;
        }
    """),
    
    ui.output_data_frame("YouTube_df")
)
