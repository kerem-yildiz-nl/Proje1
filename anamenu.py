def anamenu():
    print("\033[1;32;40m")
    #print("╔"+"═"*20+"╗")
    print("╔═════════════════════╗")
    print("║\033[1;31;40m       ED APP  \033[1;32;40m      ║")
    print("║                     ║")
    print("║  1-Hesaplamalar     ║")
    print("║  2-Çizimler         ║")
    print("║  3-Oyunlar          ║")
    print("║  4-                 ║")
    print("║  4-                 ║")
    print("║  4-                 ║")
    print("║  9-Çıkış            ║")
    print("║                     ║")
    print("║    Seçimiz nedir?   ║")
    print("╚═════════════════════╝")
    secim = input()
    if secim == "1":
        import moduller.hesaplamalar
        moduller.hesaplamalar.hesapmenu()

    elif secim == "9": exit()

    else: print ("Böyle bir seçenek yok")
    anamenu()
anamenu()