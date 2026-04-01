1
arr = [10, 20, 30, 40, 50, 60, 70]

print("Elemen pada indeks ganjil:")
for i in range(len(arr)):
    if i % 2 != 0:
        print(f"Indeks {i}: {arr[i]}")

2
arr = [10, 21, 32, 45, 54, 60, 78]

print("Angka genap di posisi indeks ganjil:")
for i in range(len(arr)):
    if i % 2 != 0: # Cek indeks ganjil
        if arr[i] % 2 == 0: # Cek nilai genap
            print(f"Indeks {i} memiliki nilai genap: {arr[i]}")

3
arr = [10, 20, 30, 40, 50]
averages = []

# Kita mulai dari indeks 1 sampai n-2
for i in range(1, len(arr) - 1):
    avg = (arr[i-1] + arr[i+1]) / 2
    averages.append(avg)

print(f"Array Rata-rata Tetangga: {averages}")

4
original = [12, -5, 8, -1, 0, 7, -3]
positives = []
negatives = []

for num in original:
    if num >= 0:
        positives.append(num)
    else:
        negatives.append(num)

print(f"Positif: {positives}")
print(f"Negatif: {negatives}")

5
students = ["Andi", "Budi", "Caca", "Deni", "Eka"]
grades = [85, 92, 78, 92, 88]

# 1. Cari nilai tertinggi
max_grade = max(grades)

# 2. Cari siapa saja yang memiliki nilai tersebut
top_students = []
for i in range(len(grades)):
    if grades[i] == max_grade:
        top_students.append(students[i])

print(f"Nilai tertinggi adalah: {max_grade}")
print(f"Siswa dengan nilai tertinggi: {', '.join(top_students)}")