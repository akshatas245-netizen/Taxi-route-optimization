import random

class TaxiEnv:
    def __init__(self, df):
        print("ENV FILE LOADED")

        # Get all unique locations
        self.locations = list(set(df["source"]).union(set(df["destination"])))

        # Create mappings
        self.state_map = {loc: i for i, loc in enumerate(self.locations)}
        self.reverse_map = {i: loc for loc, i in self.state_map.items()}

        self.n_states = len(self.locations)
        self.n_actions = len(self.locations)

        print("TaxiEnv CREATED with", self.n_states, "states")

    def reset(self):
        loc = random.choice(self.locations)
        return self.state_map[loc]

    def step(self, action):
        # Random next location (simple simulation)
        next_loc = random.choice(self.locations)

        reward = random.randint(-5, 10)

        done = random.random() < 0.2

        return self.state_map[next_loc], reward, done