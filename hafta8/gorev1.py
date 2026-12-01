yakit = int(input("istediğin yakıt miktarını yaz ",))

if yakit >= 10:
   yakit -= 10
   print("uçuş  başarılı!")
else:
   print("yakit yetersiz!")
if yakit <= 5:
   print("kritik yakıt")
