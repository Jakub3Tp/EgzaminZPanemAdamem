from Pytanie import Pytanie


class PytanieWielokrotnegoWyboru(Pytanie):
    def __init__(self, tresc, obraz, odpowiedzi, indeksy):
        super().__init__(tresc, obraz)
        self.__odpowedzi = odpowiedzi
        self.__prawidlowe = indeksy

    def sprawdz(self, odpowiedzi: list[int]) -> bool:
        #return sorted(self.__prawidlowe) == sorted(odpowiedzi)
        for odpowiedz in odpowiedzi:
            if odpowiedz not in self.__odpowedzi:
                return False
        return True

    @property
    def odpowiedzi(self):
        return self.__odpowedzi