import random
icerik="+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"
parola = ""
uzunluk = int(input("şifreniz kaç haneli olsun (max=12)(min=4)"))
for i in range(uzunluk):
    parola += random.choice(icerik)
print(parola)
