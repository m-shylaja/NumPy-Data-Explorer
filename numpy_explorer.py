import numpy as np
import time

print("------ NumPy Data Explorer ------\n")

arr1 = np.array([10, 20, 30, 40])
arr2 = np.arange(1, 11)
arr3 = np.linspace(0, 1, 5)

print("Array 1:", arr1)
print("Array 2:", arr2)
print("Array 3:", arr3)

print("\nIndexing Example:", arr1[2])
print("Slicing Example:", arr2[2:7])

print("\nAddition:", arr1 + 5)
print("Multiplication:", arr2 * 2)
print("Square Root:", np.sqrt(arr1))

matrix = np.array([[1, 2, 3], [4, 5, 6]])

print("\nMatrix:\n", matrix)
print("Column-wise sum:", matrix.sum(axis=0))
print("Row-wise sum:", matrix.sum(axis=1))

data = np.array([10, 20, 30, 40, 50, 60])

print("\nMean:", np.mean(data))
print("Median:", np.median(data))
print("Standard Deviation:", np.std(data))

arr_r = np.arange(1, 10).reshape(3, 3)
print("\nReshaped Array:\n", arr_r)

broadcasted = arr_r + np.array([1, 2, 3])
print("Broadcasted Addition:\n", broadcasted)

np.save("sample_data.npy", data)
loaded_data = np.load("sample_data.npy")
print("\nLoaded Data:", loaded_data)

np_arr = np.arange(1_000_000)
py_list = list(range(1_000_000))

start = time.time()
np_arr * 2
numpy_time = time.time() - start

start = time.time()
[x * 2 for x in py_list]
python_time = time.time() - start

print("\nPerformance Comparison:")
print(f"NumPy Time: {numpy_time:.6f} seconds")
print(f"Python List Time: {python_time:.6f} seconds")
print(f"NumPy is approximately {python_time / numpy_time:.2f}x faster!")
