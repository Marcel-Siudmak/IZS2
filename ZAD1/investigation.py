import csv
import os
from simulation import run_bernoulli_simulation
from matplotlib import pyplot as plt
import numpy as np
OUTPUT_PLOTS_DIR = "ZAD1/OUTPUT/PLOTS/Investigation/"
OUTPUT_TABLES_DIR = "ZAD1/OUTPUT/TABLES/"
os.makedirs(OUTPUT_PLOTS_DIR, exist_ok=True)
os.makedirs(OUTPUT_TABLES_DIR, exist_ok=True)

def investigate_p_effect():
    """Badanie wpływu parametru p na pozycję końcową."""
    print("Badanie wpływu p...")
    N = 1000
    M = 2000
    p_values = [0.2, 0.5, 0.8]
    
    csv_path = os.path.join(OUTPUT_TABLES_DIR, "p_effect_stats.csv")
    with open(csv_path, 'w', newline='') as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(["p", "N", "M", "Srednia_Empiryczna", "Srednia_Teoretyczna", "Odchylenie_Empiryczne"])
    
        plt.figure(figsize=(12, 7))
        for p in p_values:
            positions = [sum(run_bernoulli_simulation(N, p=p)) for _ in range(M)]
            plt.hist(positions, bins=50, alpha=0.6, density=True, label=f'p={p}')
            
            avg = np.mean(positions)
            std = np.std(positions)
            writer.writerow([p, N, M, f"{avg:.2f}", f"{N*p}", f"{std:.2f}"])
            print(f"p={p}: Zapisano do CSV.")

        plt.title(f"Rozkład pozycji końcowej dla N={N} i różnych p")
        plt.xlabel("Pozycja końcowa (Suma sukcesów)")
        plt.ylabel("Gęstość")
        plt.legend()
        plt.grid(True, alpha=0.3)
        plt.savefig(os.path.join(OUTPUT_PLOTS_DIR, "investigation_p_effect.png"))
        plt.close()
    print(f"Tabela z wynikami zapisana w: {csv_path}")


def investigate_N_effect():
    """Badanie wpływu liczby kroków N na rozrzut wyników."""
    print("\nBadanie wpływu N...")
    p = 0.5
    M = 2000
    N_values = [100, 500, 1000]
    
    csv_path = os.path.join(OUTPUT_TABLES_DIR, "N_effect_stats.csv")
    with open(csv_path, 'w', newline='') as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(["N", "p", "M", "Odchylenie_Empiryczne", "Odchylenie_Teoretyczne"])

        plt.figure(figsize=(12, 7))
        for N in N_values:
            positions = [sum(run_bernoulli_simulation(N, p=p)) for _ in range(M)]
            centered_positions = [pos - (N*p) for pos in positions]
            plt.hist(centered_positions, bins=50, alpha=0.5, density=True, label=f'N={N}')
            
            std = np.std(positions)
            theo_std = np.sqrt(N*p*(1-p))
            writer.writerow([N, p, M, f"{std:.2f}", f"{theo_std:.2f}"])
            print(f"N={N}: Zapisano do CSV.")

        plt.title(f"Wpływ N na rozrzut (Scentrowane wokół średniej)")
        plt.xlabel("Odchylenie od oczekiwanej pozycji")
        plt.ylabel("Gęstość")
        plt.legend()
        plt.grid(True, alpha=0.3)
        plt.savefig(os.path.join(OUTPUT_PLOTS_DIR, "investigation_N_effect.png"))
        plt.close()
    print(f"Tabela z wynikami zapisana w: {csv_path}")

if __name__ == "__main__":
    investigate_p_effect()
    investigate_N_effect()
