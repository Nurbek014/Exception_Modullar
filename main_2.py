from datetime import date

yil = int(input("Yil: "))
oy = int(input("Oy: "))
kun = int(input("Kun: "))

tugilgan_sana = date(yil, oy, kun)
hozirgi_kun = date.today()

kun_otdi = hozirgi_kun - tugilgan_sana

print(f"{kun_otdi.days} kun o'tdi")
