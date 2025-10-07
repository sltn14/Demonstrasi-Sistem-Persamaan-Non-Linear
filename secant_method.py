import math
import numpy as np

def secant_method(x0, y0, tol=1e-6, max_iter=100, h=1e-5):
    """
    Metode Secant untuk sistem persamaan non-linear
    """
    print(f"\n=== METODE SECANT ===")
    print("Iter\tx\t\ty\t\t|Δx|\t\t|Δy|")
    print("-" * 60)
    
    x, y = x0, y0
    iterations = []
    
    print(f"0\t{x:.6f}\t{y:.6f}\t-\t\t-")
    
    # Nilai awal kedua (dengan perturbasi kecil)
    x1 = x0 + 0.1
    y1 = y0 + 0.1
    
    for i in range(1, max_iter + 1):
        # Hitung fungsi di titik saat ini dan sebelumnya
        f1_x0 = x**2 + x*y - 10
        f2_x0 = y + 3*x*y**2 - 57
        
        f1_x1 = x1**2 + x1*y1 - 10
        f2_x1 = y1 + 3*x1*y1**2 - 57
        
        # Hitung turunan numerik
        df1_dx = (f1_x1 - f1_x0) / (x1 - x) if x1 != x else 1e-5
        df1_dy = (f1_x1 - f1_x0) / (y1 - y) if y1 != y else 1e-5
        df2_dx = (f2_x1 - f2_x0) / (x1 - x) if x1 != x else 1e-5
        df2_dy = (f2_x1 - f2_x0) / (y1 - y) if y1 != y else 1e-5
        
        # Matriks Jacobian numerik
        J = np.array([
            [df1_dx, df1_dy],
            [df2_dx, df2_dy]
        ])
        
        # Vektor F
        F = np.array([-f1_x0, -f2_x0])
        
        try:
            # Selesaikan sistem linear
            delta = np.linalg.solve(J, F)
        except np.linalg.LinAlgError:
            print("Matriks Jacobian singular")
            break
        
        # Simpan nilai lama untuk selisih
        x_old, y_old = x, y
        
        # Update nilai untuk iterasi berikutnya
        x1, y1 = x, y  # Nilai sebelumnya
        x, y = x + delta[0], y + delta[1]  # Nilai baru
        
        # Hitung selisih
        delta_x = abs(x - x_old)
        delta_y = abs(y - y_old)
        
        print(f"{i}\t{x:.6f}\t{y:.6f}\t{delta_x:.6f}\t{delta_y:.6f}")
        iterations.append((x, y, delta_x, delta_y))
        
        # Cek konvergensi
        if delta_x < tol and delta_y < tol:
            print(f"\nKonvergen dalam {i} iterasi")
            return x, y, iterations
    
    print(f"\nTidak konvergen setelah {max_iter} iterasi")
    return x, y, iterations

# Test Secant
if __name__ == "__main__":
    x_sec, y_sec, iter_sec = secant_method(1.5, 3.5)