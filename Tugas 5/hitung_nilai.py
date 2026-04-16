# Fungsi untuk menghitung rata-rata nilai dari sebuah list
def calculate_average(grades: list[float]) -> float:
    if not grades:
        return 0.0
    return sum(grades) / len(grades)

# Fungsi untuk mengonversi nilai angka menjadi indeks huruf (Grade)
def get_letter_grade(average_score: float) -> str:
    if average_score >= 85:
        return "A"
    if average_score >= 70:
        return "B"
    return "C"

# Fungsi untuk mengecek status kelulusan berdasarkan grade yang didapat
def is_passing(letter_grade: str) -> bool:
    return letter_grade in ["A", "B"]

# Fungsi utama untuk memproses seluruh alur penilaian mahasiswa
def process_student_grades(grades: list[float]):
    average_score = calculate_average(grades)
    letter_grade = get_letter_grade(average_score)
    
    # Menentukan pesan kelulusan menggunakan ternary operator
    status_message = "Selamat Kamu Lulus" if is_passing(letter_grade) else "Maaf Kamu Tidak Lulus"
    
    print(status_message)
    print(f"Grade {letter_grade}")

# Entry point program
if __name__ == "__main__":
    student_scores = [80.0, 90.0, 75.0]
    process_student_grades(student_scores)