class shaxs:
    odamlar_soni = 0

    def init(self, ism, familiya, tyil, jshshir):
        self.ism = ism
        self.familiya = familiya
        self.tyil = tyil
        self.jshshir = jshshir
        shaxs.odamlar_soni += 1

    def get_jshshir(self):
        return self.__jshshir

    def set_jshshir(self, x):
        self.__jshshir = x

    def get_info(self):
        return f"{self.ism} {self.familiya} {self.tyil}"

    @classmethod
    def odamlar(cls):
        return cls.odamlar_soni


class fan:
    def __init(self, nomi):
        self.nomi = nomi


class talaba(shaxs):
    talabalar_soni = 0

    def init(self, ism, familiya, tyil, jshshir, idraqam):
        super().init(ism, familiya, tyil, jshshir)
        self.id = idraqam
        self.fanlar = []
        talaba.talabalar_soni += 1

    def get_id(self):
        return self.__id

    def set_id(self, y):
        self.__id = y

    def fanga_yozil(self, f):
        self.fanlar.append(f)

    def remove_fan(self, f):
        if f in self.fanlar:
            self.fanlar.remove(f)
        else:
            return "siz bu fanga yozilmagansiz"

    def get_info(self):
        return f"{self.ism} {self.__id} {[i.nomi for i in self.fanlar]}"

    @classmethod
    def talabalar(cls):
        return cls.talabalar_soni


class professor(shaxs):
    def __init(self, ism, familiya, tyil, jshshir, fan_nomi):
        super().init(ism, familiya, tyil, jshshir)
        self.fan_nomi = fan_nomi

    def get_info(self):
        return f"prof {self.ism} {self.fan_nomi}"


class foydalanuvchi(shaxs):
    def init(self, ism, familiya, tyil, jshshir, login):
        super().init(ism, familiya, tyil, jshshir)
        self.login = login

    def get_info(self):
        return f"user {self.login}"


class admin(foydalanuvchi):
    def ban_user(self):
        print("foydalanuvchi bloklandi")

    def get_info(self):
        return f"admin {self.login}"


class sotuvchi(shaxs):
    def init(self, ism, familiya, tyil, jshshir, dok):
        super().init(ism, familiya, tyil, jshshir)
        self.dok = dok

    def get_info(self):
        return f"sotuvchi {self.ism} {self.dok}"


class mijoz(shaxs):
    def init(self, ism, familiya, tyil, jshshir, pul):
        super().init(ism, familiya, tyil, jshshir)
        self.pul = pul

    def get_info(self):
        return f"mijoz {self.ism} {self.pul}"


f1 = fan("informatika")
f2 = fan("geografiya")

t1 = talaba("jasur", "rustamov", 2004, 59318, "id315")
t1.fanga_yozil(f1)
print(t1.get_info())
print(t1.remove_fan(f2))

p1 = professor("dilnoza", "karimova", 1976, 84219, "geografiya")
print(p1.get_info())

a1 = admin("shohruh", "murodov", 1997, 67402, "shox_adm")
a1.ban_user()
print(a1.get_info())

s1 = sotuvchi("kamola", "rahimova", 1993, 39184, "baraka")
print(s1.get_info())

m1 = mijoz("bobur", "qodirov", 2006, 72851, 320)
print(m1.get_info())

print(shaxs.odamlar(), talaba.talabalar())