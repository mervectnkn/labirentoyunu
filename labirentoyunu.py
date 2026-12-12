labirent = [
    [2, 0, 1, 0, 0],
    [1, 0, 1, 0, 1],
    [0, 0, 0, 0, 1],
    [1, 1, 0, 0, 0],
    [0, 1, 0, 0, 3],
]

x = 0
y = 0

while True:
    print()
    for satir in labirent:
        gorunum = ""
        for hucre in satir:
            if hucre == 0:
                gorunum += "."
            elif hucre == 1:
                gorunum += "#"
            elif hucre == 2:
                gorunum += "P"
            elif hucre == 3:
                gorunum += "C"
        print(gorunum)
    print()

    print("W: Yukari\nS: Asagi\nA: Sol\nD: Sag")
    hareket = input("Hareket: ").strip().lower()

    yeni_x = x
    yeni_y = y

    if hareket == "w":
        yeni_x -= 1
    elif hareket == "s":
        yeni_x += 1
    elif hareket == "a":
        yeni_y -= 1
    elif hareket == "d":
        yeni_y += 1
    else:
        print("\nUyari: Gecersiz tus! Lutfen W, A, S veya D girin.")
        continue

    if yeni_x < 0 or yeni_x >= 5 or yeni_y < 0 or yeni_y >= 5:
        print("\nUyari: Labirentin disina cikamazsiniz!")
        continue

    if labirent[yeni_x][yeni_y] == 1:
        print("\nUyari: Duvara carptiniz, bu yone gidemezsiniz!")
        continue

    if labirent[yeni_x][yeni_y] == 3:
        labirent[x][y] = 0
        labirent[yeni_x][yeni_y] = 2
        x = yeni_x
        y = yeni_y

        print()
        for satir in labirent:
            gorunum = ""
            for hucre in satir:
                if hucre == 0:
                    gorunum += "."
                elif hucre == 1:
                    gorunum += "#"
                elif hucre == 2:
                    gorunum += "P"
                elif hucre == 3:
                    gorunum += "C"
            print(gorunum)
        print("\nTebrikler! Cikisi buldunuz.")
        break

    labirent[x][y] = 0  
    x = yeni_x
    y = yeni_y
    labirent[x][y] = 2  