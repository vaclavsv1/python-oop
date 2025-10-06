class Zamestnanec:
    """
    Třída představuje zaměstnance ve firmě.
    """

    def __init__(self, jmeno: str, prijmeni: str, pozice: str, plat: float, vek: int, oddeleni: str):
        self.jmeno = str(jmeno)
        self.prijmeni = str(prijmeni)
        self.pozice = str(pozice)
        self.plat = float(plat)
        self.vek = int(vek)
        self.oddeleni = str(oddeleni)

    def rocni_plat(self):
        """Vrátí roční plat zaměstnance."""
        return self.plat * 12

    def zvys_plat(self, procenta: float):
        """Zvýší plat o dané procento."""
        self.plat += self.plat * (procenta / 100)
        return f"Nový plat po zvýšení o {procenta}% je {self.plat:.2f} Kč"

    def vypis(self):
        """Vypíše základní informace o zaměstnanci."""
        return (f"Jméno: {self.jmeno} {self.prijmeni}\n"
                f"Pozice: {self.pozice}\n"
                f"Oddělení: {self.oddeleni}\n"
                f"Věk: {self.vek} let\n"
                f"Měsíční plat: {self.plat} Kč\n"
                f"Roční plat: {self.rocni_plat()} Kč")

seznam_zamestnancu = [
    Zamestnanec("Jan", "Novák", "Programátor", 45000, 29, "IT"),
    Zamestnanec("Petra", "Dvořáková", "Účetní", 38000, 34, "Finance"),
    Zamestnanec("Tomáš", "Král", "Projektový manažer", 52000, 41, "Management"),
    Zamestnanec("Lucie", "Havlíková", "HR specialistka", 40000, 31, "HR"),
    Zamestnanec("David", "Beneš", "Technik", 36000, 27, "Servis"),
    Zamestnanec("Jana", "Procházková", "Recepční", 30000, 25, "Administrativa"),
    Zamestnanec("Marek", "Svoboda", "Grafik", 42000, 33, "Marketing"),
    Zamestnanec("Eva", "Kučerová", "Analytik", 47000, 38, "IT"),
    Zamestnanec("Filip", "Horák", "Tester", 39000, 28, "IT"),
    Zamestnanec("Anna", "Křížová", "Produktová manažerka", 55000, 36, "Obchod")
]

for zam in seznam_zamestnancu:
    print(zam.vypis())
    print(zam.zvys_plat(5))
    print("-" * 50)