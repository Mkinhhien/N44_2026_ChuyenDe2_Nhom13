import time


def fibonacci_recursive(n):
    if n <= 1:
        return n
    return fibonacci_recursive(n - 1) + fibonacci_recursive(n - 2)


def generate_fibonacci_recursive(n_terms):
    return [fibonacci_recursive(i) for i in range(n_terms)]


if __name__ == "__main__":

    n = 43
    print(f"Đang tính {n} số Fibonacci đầu tiên bằng phương pháp đệ quy...\n")
    start_time = time.perf_counter()
    fib_sequence = generate_fibonacci_recursive(n)
    end_time = time.perf_counter()
    execution_time = end_time - start_time
    print("Dãy Fibonacci:")
    print(fib_sequence)
    print("\n--- Thống kê thời gian ---")
    print(f"Thời gian chạy: {execution_time:.6f} giây")