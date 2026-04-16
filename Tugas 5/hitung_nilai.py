def hitung(n1, n2, n3):
    t = n1 + n2 + n3
    r = t / 3

    if r >= 85:
        print("Selamat Kamu Lulus")
        print("Grade A")
    elif r >= 70:
        print("Selamat Kamu Lulus")
        print("Grade B")
    else:
        print("Maaf Kamu Tidak Lulus")
        print("Grade C")
        
    return r

hitung(80, 90, 75)