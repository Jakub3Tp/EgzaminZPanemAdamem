from abc import ABC, abstractmethod


class Pytanie(ABC):
    #pole = 0
    pole = 1

    def __init__(self, tresc, obraz):
        self._tresc = tresc
        self._nazwa_pliku = obraz
        self._punkty = 1
        #self.pole += 1 tak się sprawdza ile razy się program odpalił

    @abstractmethod
    def sprawdz(self, odpowiedzi: list[int]) -> bool:
        pass

    @property
    def tresc(self):
        return self._tresc