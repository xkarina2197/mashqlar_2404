# 1-misol
class Odam:
    def __init__(self, ism, yosh):
        self.ism = ism
        self.yosh = yosh

    def salom(self):
        print(f"Salom", end=" ")

class Talaba(Odam):
    def salom(self):
        super().salom()
        print(f"men talaba man")


o1 = Odam("Ali", 22)
o1.salom()

o2 = Talaba("aziz", 8)
o2.salom()

# 2-misol
class Hayvon:
    def __init__(self, nomi):
        self.nomi = nomi

    def ovoz(self):
        print("Ovoz chiqardi", end=" ")

class Mushuk(Hayvon):
    def ovoz(self):
        super().ovoz()
        print("miyov")


h1 = Hayvon("Hayvon1")
h1.ovoz()

m1 = Mushuk("Mushik")
m1.ovoz()


# 3-misopl
class Transport:
    def __init__(self, model):
        self.model = model

    def harakat(self):
        print(f"Harakatlanmoqda", end="  ")

class Mashina(Transport):
    def harakat(self):
        super().harakat()
        print(f"Mashina yurmaoqda")

t1 = Transport("cobalt")
t1.harakat()

m1 = Mashina("Nexia")
m1.harakat()

# 4-misol
class Kitob:
    def __init__(self, nomi, muallif):
        self.nomi = nomi
        self.muallif = muallif

    def info(self):
        print(f"kitob 1")


class Darslik(Kitob):
    def info(self):
        print(f"Bu darslik")
        super().info()

k1 = Kitob("hamlet", "no'malum")
k1.info()

d1 = Darslik("Kitob1", "no'malum")
d1.info()

# 5-misol
class Ishchi:
    def __init__(self, ism, maosh):
        self.ism = ism
        self.maosh = maosh

    def ishla(self):
        print(f"Ishlamoqda")

class Dasturchi(Ishchi):
    def ishla(self):
        super().ishla()
        print(f"kod yozmoqda")

i1 = Ishchi("Ali", 23000)
i1.ishla()

d1 = Dasturchi("Aziz", 45000)
d1.ishla()

# 6-misol
class Telefon:
    def __init__(self, model):
        self.model = model

    def qongiroq(self):
        print(f"Qongiroq qilinmoqda")

class Smartfon(Telefon):
    def qongiroq(self):
        super().qongiroq()
        print(f"Video qongiroq")

t1 = Telefon("iphone")
t1.qongiroq()

s1 = Smartfon("Samsung")
s1.qongiroq()
