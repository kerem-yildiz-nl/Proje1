def hesapmenu():
    while True:
        def topla(a,b): return a+b
        def fark(a,b): return a-b
        def carp(a,b): return a*b
        def bol(a,b): return a/b
        def kare(a,b): return a**b

        print("İŞLEMLER MENUSU")
        print("===============")
        print("1-Toplama")
        print("2-Çarpma")
        print("3-Çıkarma")
        print("4-Bölme")
        print("5-Karesi")
        secim = input("Seçiminiz nedir(1/2/3/4/5)?")
        s1 = int(input("Birinci sayı:"))
        s2 = int(input("İkinci sayı:"))
    
        if secim == "1":
            print(topla(s1,s2))
        elif secim == "2":
            print(carp(s1,s2))
        elif secim == "3":
         print(fark(s1,s2))
        elif secim == "4":
            print(bol(s1,s2))
        elif secim == "5":
            print(kare(s1,s2))
        devam = input("Devam etmek istermisiniz? (E/H)")
        if devam == "H" or devam == "h":
            break