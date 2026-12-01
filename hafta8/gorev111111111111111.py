# Öğrenciden istenen: Oyuncuya uçuş ve yakıt doldurma seçenekleri sun. Seçime göre yakıtı azalt veya artır
yakit = 10

print("1 - Uçuş Yap(-10)")
print("2 - Yakıt Doldur(+10)")

secim = input("Seçimin: ")

if secim == "1":
    print("Uçuş Başlıyor")
    yakit -= 10
    print("yakıtınız:",yakit)

elif secim == "2":
    print("Yakıt Dolduruluyor")
    yakit += 10
    print("yakıtınız:",yakit)
    

else:
    print("Geçersiz Tercih")