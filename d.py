import cvxpy as cp
import numpy as np

# 1. Dữ liệu đầu vào
nodes = ['S', 'P1', 'P2', 'P3', 'P4', 'T']
node_idx = {name: i for i, name in enumerate(nodes)}

edges = [
    ('S', 'P1', 20), ('S', 'P2', 33), ('P1', 'P2', 15),
    ('P1', 'P3', 50), ('P2', 'P3', 25), ('P2', 'P4', 45),
    ('P3', 'P4', 15), ('P3', 'T', 45), ('P4', 'T', 20)
]

n, m = len(nodes), len(edges)
A = np.zeros((n, m))
c = np.zeros(m)

# 2. Xây dựng ma trận liên thuộc A và vector chi phí c
for e_idx, (u, v, w) in enumerate(edges):
    A[node_idx[u], e_idx] = 1    # Luồng đi ra
    A[node_idx[v], e_idx] = -1   # Luồng đi vào
    c[e_idx] = w

b = np.zeros(n)
b[node_idx['S']] = 1             # Nguồn cấp điện
b[node_idx['T']] = -1            # Điểm nhận điện

# 3. Mô hình tối ưu lồi
x = cp.Variable(m, nonneg=True)
objective = cp.Minimize(c @ x)
constraints = [A @ x == b]
prob = cp.Problem(objective, constraints)
prob.solve(solver=cp.HIGHS)

# 4. Hậu xử lý kết quả
print(f"Trạng thái: {prob.status}")
print(f"Tổng chiều dài dây tối ưu: {prob.value:.2f} m")
for e_idx, val in enumerate(x.value):
    if val > 0.5:
        u, v, w = edges[e_idx]
        print(f"  Chọn tuyến {u} -> {v} ({w} m)")