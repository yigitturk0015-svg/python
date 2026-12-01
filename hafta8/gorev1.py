yakit = int(input("istediğin yakıt miktarını yaz ",))

if yakit >= 10:
   yakit -= 10
   print("uçuş  başarılı!")
elif yakit <= 5:
   print("kritik yakit")
else:
   print("yakit yetersiz!")
