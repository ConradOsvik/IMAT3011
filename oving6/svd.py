import numpy as np
import matplotlib.pyplot as plt

def svdApprox(A, k):
    # A: 2D numpy array (float)
    # k: integer, 1 <= k <= rank(A)
    U, s, Vt = np.linalg.svd(A, full_matrices=False)  # U (m,kmax), s (kmax,), Vt (kmax,n)
    r = np.sum(s > 0)  # raw count of positive sing vals (you can use a tol if you prefer)
    if k > r:
        raise ValueError(f"k={k} > rank(A)={r}")
    # build Sigma_k as vector s[:k], then reconstruct A_k = U[:,:k] @ diag(s[:k]) @ Vt[:k,:]
    Uk = U[:, :k]
    Sk = s[:k]
    Vtk = Vt[:k, :]
    Ak = (Uk * Sk) @ Vtk   # broadcasting: Uk * Sk scales columns of Uk by Sk
    return Ak, (U, s, Vt)

def relError(A, Ak):
    num = np.linalg.norm(A - Ak, ord='fro')
    den = np.linalg.norm(A, ord='fro')
    return num / den

# Example usage on an image
A = plt.imread("mm.gif").astype(float)  # path to mm.gif from project
# if imread returns values in [0,1], scale:
if A.max() <= 1.0:
    A = 255.0 * A
A = A.squeeze()  # ensure 2D
print("shape", A.shape)

# Compute rank with tolerances
s = np.linalg.svd(A, compute_uv=False)
for tol in [None, 1e-3, 1e-2, 1e-1, 1.0]:
    if tol is None:
        r = np.linalg.matrix_rank(A)
    else:
        r = np.linalg.matrix_rank(A, tol=tol)
    print("tol", tol, "rank", r)

# Display k=8 and k=32 approximations
for k in [8, 32]:
    Ak, _ = svdApprox(A, k)
    plt.figure(figsize=(4,4))
    plt.title(f"k={k}")
    plt.imshow(np.clip(Ak, 0, 255).astype(np.uint8), cmap='gray')
    plt.axis('off')
plt.show()

