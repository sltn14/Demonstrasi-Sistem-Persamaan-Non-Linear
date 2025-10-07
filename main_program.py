import matplotlib.pyplot as plt
from iterasi_titik_tetap import iterasi_titik_tetap
from newton_raphson import newton_raphson
from secant_method import secant_method


def main():
    """
    Program utama untuk membandingkan semua metode
    """
    print("=" * 70)
    print("SOLUSI SISTEM PERSAMAAN NON-LINEAR")
    print("f1(x,y) = x² + xy - 10 = 0")
    print("f2(x,y) = y + 3xy² - 57 = 0")
    print("Tebakan awal: x0 = 1.5, y0 = 3.5")
    print("Toleransi: 1e-6")
    print("=" * 70)
    
    # Jalankan semua metode
    results = {}
    
    # 1. Iterasi Titik Tetap - Jacobi
    x_j, y_j, iter_j = iterasi_titik_tetap(1.5, 3.5, method='jacobi')
    results['Jacobi'] = (x_j, y_j, len(iter_j))
    
    # 2. Iterasi Titik Tetap - Seidel
    x_s, y_s, iter_s = iterasi_titik_tetap(1.5, 3.5, method='seidel')
    results['Seidel'] = (x_s, y_s, len(iter_s))
    
    # 3. Newton-Raphson
    x_n, y_n, iter_n = newton_raphson(1.5, 3.5)
    results['Newton-Raphson'] = (x_n, y_n, len(iter_n))
    
    # 4. Secant
    x_sc, y_sc, iter_sc = secant_method(1.5, 3.5)
    results['Secant'] = (x_sc, y_sc, len(iter_sc))
    
    # Tampilkan perbandingan
    print("\n" + "=" * 70)
    print("PERBANDINGAN METODE")
    print("=" * 70)
    print("Metode\t\t\tx\t\ty\t\tIterasi")
    print("-" * 70)
    
    for method, (x, y, iter_count) in results.items():
        print(f"{method:15}\t{x:.6f}\t{y:.6f}\t{iter_count}")
    
    # Plot konvergensi
    plot_konvergensi(iter_j, iter_s, iter_n, iter_sc)

def plot_konvergensi(iter_j, iter_s, iter_n, iter_sc):
    """
    Plot perbandingan konvergensi semua metode
    """
    plt.figure(figsize=(12, 8))
    
    # Plot untuk x
    plt.subplot(2, 1, 1)
    iter_counts_j = range(1, len(iter_j) + 1)
    iter_counts_s = range(1, len(iter_s) + 1)
    iter_counts_n = range(1, len(iter_n) + 1)
    iter_counts_sc = range(1, len(iter_sc) + 1)
    
    delta_x_j = [iter[2] for iter in iter_j]
    delta_x_s = [iter[2] for iter in iter_s]
    delta_x_n = [iter[2] for iter in iter_n]
    delta_x_sc = [iter[2] for iter in iter_sc]
    
    plt.semilogy(iter_counts_j, delta_x_j, 'o-', label='Jacobi', linewidth=2)
    plt.semilogy(iter_counts_s, delta_x_s, 's-', label='Seidel', linewidth=2)
    plt.semilogy(iter_counts_n, delta_x_n, '^-', label='Newton-Raphson', linewidth=2)
    plt.semilogy(iter_counts_sc, delta_x_sc, 'd-', label='Secant', linewidth=2)
    
    plt.xlabel('Iterasi')
    plt.ylabel('|Δx| (log scale)')
    plt.title('Konvergensi Nilai x')
    plt.legend()
    plt.grid(True, alpha=0.3)
    
    # Plot untuk y
    plt.subplot(2, 1, 2)
    delta_y_j = [iter[3] for iter in iter_j]
    delta_y_s = [iter[3] for iter in iter_s]
    delta_y_n = [iter[3] for iter in iter_n]
    delta_y_sc = [iter[3] for iter in iter_sc]
    
    plt.semilogy(iter_counts_j, delta_y_j, 'o-', label='Jacobi', linewidth=2)
    plt.semilogy(iter_counts_s, delta_y_s, 's-', label='Seidel', linewidth=2)
    plt.semilogy(iter_counts_n, delta_y_n, '^-', label='Newton-Raphson', linewidth=2)
    plt.semilogy(iter_counts_sc, delta_y_sc, 'd-', label='Secant', linewidth=2)
    
    plt.xlabel('Iterasi')
    plt.ylabel('|Δy| (log scale)')
    plt.title('Konvergensi Nilai y')
    plt.legend()
    plt.grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('konvergensi_metode.png', dpi=300, bbox_inches='tight')
    plt.show()

if __name__ == "__main__":
    main()