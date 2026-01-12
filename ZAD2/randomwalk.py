import random
import math
import os
import csv
import matplotlib.pyplot as plt

def random_in_bernoulli_distribution(p):
    return 1 if random.random() < p else 0

def generate_random_walk(N, p):
    position = 0
    positions = [position]
    for _ in range(N):
        position += random_in_bernoulli_distribution(p) * 2 - 1
        positions.append(position)
    return positions

def calculate_stats(M, N, p):
    final_positions = []
    for _ in range(M):
        pos = 0
        for _ in range(N):
            pos += random_in_bernoulli_distribution(p) * 2 - 1
        final_positions.append(pos)
    
    mean_pos = sum(final_positions) / M
    
    # Sample standard deviation
    if M > 1:
        variance = sum((x - mean_pos) ** 2 for x in final_positions) / (M - 1)
        std_dev = math.sqrt(variance)
    else:
        std_dev = 0.0
        
    sem = std_dev / math.sqrt(M) # Standard Error of the Mean
    
    # 95% Confidence Interval
    # Z-score for 95% is approx 1.96
    margin_of_error = 1.96 * sem
    ci_lower = mean_pos - margin_of_error
    ci_upper = mean_pos + margin_of_error
    
    return mean_pos, (ci_lower, ci_upper), final_positions

def plot_final_positions_distribution(final_positions, M, N, p):
    output_dir = os.path.join(os.path.dirname(__file__), 'OUTPUT', 'PLOTS')
    os.makedirs(output_dir, exist_ok=True)
    
    plt.figure(figsize=(10, 6))
    plt.hist(final_positions, bins='auto', color='skyblue', edgecolor='black', alpha=0.7)
    plt.title(f"Rozkład pozycji końcowej (M={M}, N={N}, p={p})")
    plt.xlabel("Pozycja końcowa")
    plt.ylabel("Liczba wystąpień")
    plt.grid(True, alpha=0.3)
    
    filename = f"dist_M={M}_N={N}_p={p}.png"
    filepath = os.path.join(output_dir, filename)
    plt.savefig(filepath)
    plt.close()
    print(f"Plot saved to {filepath}")

def plot_sample_trajectories(N, p, num_samples=5):
    output_dir = os.path.join(os.path.dirname(__file__), 'OUTPUT', 'PLOTS')
    os.makedirs(output_dir, exist_ok=True)
    
    plt.figure(figsize=(10, 6))
    for i in range(num_samples):
        positions = generate_random_walk(N, p)
        plt.plot(positions, label=f'Trajektoria {i+1}')
        
    plt.title(f"Przykładowe trajektorie (N={N}, p={p})")
    plt.xlabel("Krok")
    plt.ylabel("Pozycja")
    if num_samples <= 10:
        plt.legend()
    plt.grid(True, alpha=0.3)
    
    filename = f"traj_N={N}_p={p}.png"
    filepath = os.path.join(output_dir, filename)
    plt.savefig(filepath)
    plt.close()
    print(f"Trajectories plot saved to {filepath}")

def plot_mean_vs_p(results, N):
    output_dir = os.path.join(os.path.dirname(__file__), 'OUTPUT', 'PLOTS')
    os.makedirs(output_dir, exist_ok=True)
    
    ps = [r[0] for r in results]
    means = [r[1] for r in results]
    ci_lowers = [r[2] for r in results]
    ci_uppers = [r[3] for r in results]
    
    # Calculate error bars (distance from mean)
    yerr_lower = [m - l for m, l in zip(means, ci_lowers)]
    yerr_upper = [u - m for u, m in zip(ci_uppers, means)]
    yerr = [yerr_lower, yerr_upper]
    
    plt.figure(figsize=(10, 6))
    plt.errorbar(ps, means, yerr=yerr, fmt='o-', capsize=5, color='blue', label='Średnia z 95% CI')
    
    # Theoretical trend line: Mean = N * (2p - 1)
    theoretical_means = [N * (2*p - 1) for p in ps]
    plt.plot(ps, theoretical_means, 'r--', label='Teoria: N*(2p-1)')
    
    plt.title(f"Średnia pozycja po {N} krokach w zależności od p")
    plt.xlabel("Prawdopodobieństwo p (krok +1)")
    plt.ylabel("Średnia pozycja końcowa")
    plt.legend()
    plt.grid(True, alpha=0.3)
    
    filename = f"mean_vs_p_N={N}.png"
    filepath = os.path.join(output_dir, filename)
    plt.savefig(filepath)
    plt.close()
    print(f"Mean vs P plot saved to {filepath}")

if __name__ == "__main__":
    # Parameters
    M = 1000 # Number of independent realizations
    N = 100  # Number of steps
    p_values = [0.2, 0.4, 0.5, 0.6, 0.8]
    
    results_summary = []
    
    # Ensure CSV has header if we are starting fresh or appending
    output_dir = os.path.join(os.path.dirname(__file__), 'OUTPUT', 'TABLES')
    os.makedirs(output_dir, exist_ok=True)
    csv_file = os.path.join(output_dir, 'random_walk_stats.csv')
    if not os.path.isfile(csv_file):
        with open(csv_file, mode='w', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(['M', 'N', 'p', 'Mean Position', 'CI Lower', 'CI Upper'])

    for p in p_values:
        print(f"Running simulation for p={p}...")
        mean_result, ci_result, final_positions_data = calculate_stats(M, N, p)
        
        # Store for summary plot: (p, mean, ci_lower, ci_upper)
        results_summary.append((p, mean_result, ci_result[0], ci_result[1]))
        
        print(f"  Mean: {mean_result:.2f}, CI: [{ci_result[0]:.2f}, {ci_result[1]:.2f}]")

        # Save to CSV
        with open(csv_file, mode='a', newline='') as f:
            writer = csv.writer(f)
            writer.writerow([M, N, p, mean_result, ci_result[0], ci_result[1]])
        
        # Plot distribution
        plot_final_positions_distribution(final_positions_data, M, N, p)
        
        # Plot sample trajectories
        plot_sample_trajectories(N, p, num_samples=10)

    # Plot summary
    plot_mean_vs_p(results_summary, N)
    print("All simulations completed.")
