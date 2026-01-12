from simulation import CTG_Cauchy, CTG_Bernoulli, run_cauchy_simulation, run_bernoulli_simulation
from theoretical import cauchy_pdf, bernoulli_pmf
from matplotlib import pyplot as plt
from settings import CAUCHY_N, CAUCHY_M, BERNOULLI_N, BERNOULLI_M, CAUCHY_X0, CAUCHY_GAMMA, BERNOULLI_P
import os
import numpy as np

def plot_source_distribution(simulation_func, pdf_func, title, filename, N, is_discrete=False, range_limit=None):
    """Rysuje histogram danych źródłowych + teoretyczną gęstość."""
    output_dir = "ZAD1/OUTPUT/PLOTS/Source_Distributions/"
    os.makedirs(output_dir, exist_ok=True)
    
    # KROK 1: Generowanie danych (pojedyncza seria N rzutów)
    data = simulation_func(N)
    
    plt.figure(figsize=(10, 6))
    
    # Histogram danych empirycznych
    # Dla dyskretnych (Bernoulli) ustawiamy bins tak, by słupki były wycentrowane na 0 i 1
    bins = [-0.5, 0.5, 1.5] if is_discrete else 100
    
    plt.hist(data, bins=bins, density=True, range=range_limit, alpha=0.6, color='skyblue', edgecolor='black', label='Symulacja (Histogram)')
    
    # KROK 2: Wykres teoretyczny
    if is_discrete:
        # PUNKTY dla Bernoulliego
        x = [0, 1]
        y = [pdf_func(k) for k in x]
        plt.plot(x, y, 'ro', markersize=10, label='Teoria (PMF)')
        plt.vlines(x, 0, y, colors='r', linestyles='dashed', alpha=0.5)
    else:
        # LINIA dla Cauchy'ego
        # Generujemy oś X dopasowaną do danych (z uwzględnieniem range_limit)
        limit = range_limit if range_limit else (-20, 20)
        x = np.linspace(limit[0], limit[1], 1000)
        y = [pdf_func(val) for val in x]
        plt.plot(x, y, 'r-', linewidth=2, label='Teoria (PDF)')

    plt.title(title)
    plt.xlabel("Wartość")
    plt.ylabel("Gęstość / Prawdopodobieństwo")
    plt.legend()
    plt.grid(True, alpha=0.3)
    
    path = os.path.join(output_dir, filename + f"_N={N}.png")
    plt.savefig(path)
    print(f"Wykres źródłowy zapisano w: {path}")
    plt.close()

def plot_CTG(simulation, N, M, title, filename, bins='auto', range_limit=None):
    # Definiujemy folder docelowy
    output_dir = "ZAD1/OUTPUT/PLOTS/"+simulation.__name__+"/"
    os.makedirs(output_dir, exist_ok=True)
    
    data = simulation(N, M)
    plt.figure(figsize=(10, 6))
    plt.hist(data, bins=bins, density=True, range=range_limit, alpha=0.7, color='skyblue', edgecolor='black')
    plt.title(title)
    plt.xlabel("Wartość średniej z próby")
    plt.ylabel("Gęstość prawdopodobieństwa")
    plt.grid(True, alpha=0.3)
    
    # ZAPISUJEMY (bez plt.show, które czyści wykres)
    path = os.path.join(output_dir, filename + f"_N={N}_M={M}.png")
    plt.savefig(path)
    print(f"Wykres zapisano w: {path}")
    plt.close()

def main():
    for N in [10, 100, 1000, 100000]:
        # 1. ZADANIE: Rozkłady Źródłowe (Histogram + Teoria)
        # Generujemy tylko raz dla danego N
        print(f"--- Generowanie wykresów źródłowych dla N={N} ---")
        
        # Bernoulli
        plot_source_distribution(
            lambda n: run_bernoulli_simulation(n), 
            lambda k: bernoulli_pmf(k, BERNOULLI_P),
            f"Rozkład Bernoulliego: Symulacja vs Teoria (N={N})", 
            "bernoulli_source",
            N=N, 
            is_discrete=True
        )
        
        # Cauchy
        plot_source_distribution(
            lambda n: run_cauchy_simulation(n),
            lambda x: cauchy_pdf(x, CAUCHY_X0, CAUCHY_GAMMA),
            f"Rozkład Cauchy'ego: Symulacja vs Teoria (N={N})",
            "cauchy_source",
            N=N,
            range_limit=(-10, 10) # Musimy ograniczyć widok, żeby zobaczyć kształt
        )

        for M in [10, 100, 1000, 100000]:

            # 2. ZADANIE: CTG (Średnie z prób)
            print("\n--- Generowanie wykresów CTG ---")
            print("Generowanie wykresu Bernoulliego (CTG)...")
            plot_CTG(CTG_Bernoulli, N, M, f"CTG dla Bernoulliego (Dążenie do Normalnego) N={N} M={M}", "bernoulli_ctg")
            
            print("Generowanie wykresu Cauchy'ego...")
            # Pokazujemy cały zakres, aby uwidocznić ekstremalne wartości (grube ogony)
            plot_CTG(CTG_Cauchy, N, M, f"Średnia z Cauchy'ego (Brak zbieżności do Normalnego) N={N} M={M}", "cauchy_ctg")
            
if __name__ == "__main__":
    main()
        
