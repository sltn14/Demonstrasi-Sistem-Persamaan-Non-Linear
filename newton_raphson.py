import numpy as np

def newton_raphson(x0, y0, tol=1e-6, max_iter=100):
    """
    Metode Newton-Raphson untuk sistem persamaan non-linear
    """
    print(f"\n=== NEWTON-RAPHSON ===")
    print("Iter\tx\t\ty\t\t|Δx|\t\t|Δy|")
    print("-" * 60)
    
    x, y = x0, y0
    iterations = []
    
    print(f"0\t{x:.6f}\t{y:.6f}\t-\t\t-")
    
    for i in range(1, max_iter + 1):
        # Simpan nilai sebelumnya
        x_old, y_old = x, y
        
        # Hitung fungsi
        f1 = x_old**2 + x_old*y_old - 10
        f2 = y_old + 3*x_old*y_old**2 - 57
        
        # Hitung matriks Jacobian
        J = np.array([
            [2*x_old + y_old, x_old],
            [3*y_old**2, 1 + 6*x_old*y_old]
        ])
        
        # Hitung vektor F
        F = np.array([-f1, -f2])
        
        # Selesaikan sistem linear J * Δ = F
        try:
            delta = np.linalg.solve(J, F)
        except np.linalg.LinAlgError:
            print("Matriks Jacobian singular")
            break
        
        # Update nilai
        x = x_old + delta[0]
        y = y_old + delta[1]
        
        # Hitung selisih
        delta_x = abs(delta[0])
        delta_y = abs(delta[1])
        
        print(f"{i}\t{x:.6f}\t{y:.6f}\t{delta_x:.6f}\t{delta_y:.6f}")
        iterations.append((x, y, delta_x, delta_y))
        
        # Cek konvergensi
        if delta_x < tol and delta_y < tol:
            print(f"\nKonvergen dalam {i} iterasi")
            return x, y, iterations
    
    print(f"\nTidak konvergen setelah {max_iter} iterasi")
    return x, y, iterations

# Test Newton-Raphson
if __name__ == "__main__":
    x_nr, y_nr, iter_nr = newton_raphson(1.5, 3.5)