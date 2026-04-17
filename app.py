import tkinter as tk
from tkinter import ttk
import pandas as pd
from visualize import draw_graph
from model import get_shortest_path, get_random_route


class TaxiApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Paris Travel Time Optimizer (RL)")

        self.df = pd.read_csv(
            r"C:\Users\Akshata Shastri\Downloads\archive (4)\Travel_Times - Paris.csv",
            index_col=0
        )

        print("Columns:", self.df.columns)

        self.df_clean = self.df.fillna('').astype(str)

        raw_options = self.df_clean.agg(' | '.join, axis=1).tolist()

        seen = set()
        self.route_options = []
        for item in reversed(raw_options):
            if item not in seen:
                seen.add(item)
                self.route_options.append(item)
        self.route_options = list(reversed(self.route_options))

        self.route_map = {}
        for row_str, row_vals in zip(raw_options, self.df_clean.values.tolist()):
            if row_str in self.route_options and row_str not in self.route_map:
                self.route_map[row_str] = row_vals

        tk.Label(root, text="Select Source Row").grid(row=0, column=0, padx=10, pady=10)
        tk.Label(root, text="Select Destination Row").grid(row=1, column=0, padx=10, pady=10)

        self.source_var = tk.StringVar()
        self.dest_var = tk.StringVar()

        self.source_dropdown = ttk.Combobox(
            root,
            textvariable=self.source_var,
            values=self.route_options,
            state="readonly",
            width=60
        )
        self.dest_dropdown = ttk.Combobox(
            root,
            textvariable=self.dest_var,
            values=self.route_options,
            state="readonly",
            width=60
        )

        self.source_dropdown.grid(row=0, column=1, padx=10, pady=10)
        self.dest_dropdown.grid(row=1, column=1, padx=10, pady=10)

        if self.route_options:
            self.source_dropdown.current(0)
            self.dest_dropdown.current(1 if len(self.route_options) > 1 else 0)

        tk.Button(root, text="Run RL Model", command=self.run_model).grid(
            row=2, column=0, columnspan=2, pady=10
        )

        self.status_var = tk.StringVar(value="")
        tk.Label(root, textvariable=self.status_var, fg="blue").grid(
            row=3, column=0, columnspan=2, pady=5
        )

    def run_model(self):
        source_label = self.source_var.get()
        dest_label = self.dest_var.get()

        if not source_label or not dest_label:
            self.status_var.set("Please select both source and destination.")
            return

        source = self.route_map[source_label][0]
        destination = self.route_map[dest_label][1]

        print("\nSelected Source:", source)
        print("Selected Destination:", destination)

        rl_route = get_random_route(self.df, source, destination)
        optimal_route = get_shortest_path(self.df, source, destination)

        print("SOURCE:", source)
        print("DESTINATION:", destination)
        print("RL Route:", rl_route)
        print("Optimal Route:", optimal_route)

        if not rl_route:
            self.status_var.set("RL route could not be found.")
        elif rl_route == optimal_route:
            self.status_var.set("Optimal route.")
        else:
            self.status_var.set("RL route differs from optimal route.")

        draw_graph(self.df, rl_route, optimal_route)


if __name__ == "__main__":
    root = tk.Tk()
    app = TaxiApp(root)
    root.mainloop()
