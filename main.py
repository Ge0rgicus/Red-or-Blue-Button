import random
import matplotlib.pyplot as plt
import numpy as np
import matplotlib.pyplot as plt


BASE_REWARD = 100
SURVIVAL_REWARD = 10

agent_count = 100

buttons = ["red", "blue"]

def create_population(num = agent_count):
    return [{"gene": random.random(), "reward": 0} for _ in range(num)]

population = create_population(100)

def run_population(population):
    for agent in population:
        agent["choice"] = buttons[0] if random.random() < agent["gene"] else buttons[1]
    
    red_count = sum(1 for a in population if a["choice"] == "red")
    red_ratio = red_count / len(population)

    if red_ratio > 0.5:
        survivors = [a for a in population if a["choice"] == buttons[0]]
    else:
        survivors = population[:]
    
    num_survivors = len(survivors)
    survival_rate = num_survivors / len(population)

    for agent in survivors:
        agent["reward"] += BASE_REWARD + SURVIVAL_REWARD * survival_rate
    
    return survivors, red_ratio, num_survivors

def reproduce(survivors, target_size=agent_count, mutation_rate=0.05):
    total_reward = sum(a["reward"] for a in survivors)
    new_population = []

    for _ in range(target_size):
        pick = random.uniform(0, total_reward)
        cumulative = 0
        for agent in survivors:
            cumulative += agent["reward"]
            if cumulative >= pick:
                parent = agent
                break
    
        new_gene = parent["gene"] + random.uniform(-mutation_rate, mutation_rate)
        new_gene = max(0.0, min(1.0, new_gene))  
        new_population.append({"gene": new_gene, "reward": 0})
    
    return new_population



def run_simulation(generations=50, population_size=100):
    population = create_population(population_size)
    
    history = {"red_ratio": [], "survivors": [], "avg_gene": []}
    
    for gen in range(generations):
        survivors, red_ratio, num_survivors = run_population(population)
        population = reproduce(survivors, population_size)
        
        avg_gene = sum(a["gene"] for a in population) / len(population)
        history["red_ratio"].append(red_ratio)
        history["survivors"].append(num_survivors)
        history["avg_gene"].append(avg_gene)
        
        print(f"Gen {gen+1:3d} | Red: {red_ratio:.2f} | Survivors: {num_survivors:3d} | Avg gene: {avg_gene:.3f}")
    
    # plot
    fig, axes = plt.subplots(3, 1, figsize=(10, 8), sharex=True)
    gens = range(1, generations + 1)
    
    axes[0].plot(gens, history["red_ratio"], color="#E24B4A", label="Red")
    axes[0].plot(gens, [1 - r for r in history["red_ratio"]], color="#378ADD", label="Blue")
    axes[0].axhline(0.5, color="gray", linestyle="--", linewidth=0.8)
    axes[0].set_ylabel("Ratio")
    axes[0].set_ylim(0, 1)
    axes[0].legend()
    
    axes[1].plot(gens, history["survivors"], color="#1D9E75")
    axes[1].axhline(population_size, color="gray", linestyle="--", linewidth=0.8)
    axes[1].set_ylabel("Survivors")
    axes[1].set_ylim(0, population_size + 5)
    
    axes[2].plot(gens, history["avg_gene"], color="#378ADD")
    axes[2].axhline(0.5, color="gray", linestyle="--", linewidth=0.8)
    axes[2].set_ylabel("Avg gene")
    axes[2].set_ylim(0, 1)
    axes[2].set_xlabel("Generation")
    
    plt.suptitle("Genetic Algorithm — Red vs Blue", fontsize=13)
    plt.tight_layout()
    plt.savefig("simulation.png", dpi=150)
    plt.show()
    print("Saved to simulation.png")

run_simulation(50, 10000)