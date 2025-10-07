import math

def iterasi_titik_tetap(x0, y0, tol=1e-6, max_iter=100, method='jacobi'):
    """
    Metode Iterasi Titik Tetap untuk sistem persamaan non-linear
    """
    print(f"\n=== ITERASI TITIK TETAP - {method.upper()} ===")
    print("Iter\tx\t\ty\t\t|Δx|\t\t|Δy|")
    print("-" * 60)
    
    x = x0
    y = y0
    iterations = []
    
    print(f"0\t{x:.6f}\t{y:.6f}\t-\t\t-")
    
    for i in range(1, max_iter + 1):
        # Simpan nilai sebelumnya
        x_old, y_old = x, y
        
        # Hitung x baru (g1A)
        nilai = 10 - x_old * y_old
        if nilai < 0:
            print(f"Iterasi {i}: 10 - x*y = {nilai:.6f} (negatif) -> akar tidak terdefinisi.") 
            break
        x_new = math.sqrt(nilai)
        
        if method.lower() == 'seidel':
            # Untuk Seidel, gunakan x_new yang sudah dihitung
            y_new = math.sqrt((57 - y_old) / (3 * x_new))
        else:
            # Untuk Jacobi, gunakan x_old
            y_new = math.sqrt((57 - y_old) / (3 * x_old))
        
        # Hitung selisih
        delta_x = abs(x_new - x_old)
        delta_y = abs(y_new - y_old)
        
        # Update nilai
        x, y = x_new, y_new
        
        print(f"{i}\t{x:.6f}\t{y:.6f}\t{delta_x:.6f}\t{delta_y:.6f}")
        iterations.append((x, y, delta_x, delta_y))
        
        # Cek konvergensi
        if delta_x < tol and delta_y < tol:
            print(f"\nKonvergen dalam {i} iterasi")
            return x, y, iterations
    
    print(f"\nTidak konvergen setelah {max_iter} iterasi")
    return x, y, iterations

# Test Iterasi Titik Tetap
if __name__ == "__main__":
    # Jacobi
    x_jacobi, y_jacobi, iter_jacobi = iterasi_titik_tetap(1.5, 3.5, method='jacobi')
    
    # Seidel
    x_seidel, y_seidel, iter_seidel = iterasi_titik_tetap(1.5, 3.5, method='seidel')