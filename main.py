from Pytanie import Pytanie
from PytanieWielokrotnegoWyboru import PytanieWielokrotnegoWyboru


def main():
    #pytanie = Pytanie()
    tresc = input("Podaj tresc pytania: ")
    obraz = input("Podaj obraz pytania: ")
    odpowiedzi = []
    while True:
        odpowiedz = input("Podaj odpowiedź lub -1 żeby zakończyć: ")
        if odpowiedz == "-1":
            break
        odpowiedzi.append(odpowiedz)

    print('--------------------')
    for i in range(len(odpowiedzi)):
        print(f'{i}. {odpowiedzi[i]}')

    prawidlowe = input('Podaj indeksy prawidłowych odpowiedzi rozdzielone spacją: ')
    prawidlowe = prawidlowe.split(' ')
    prawidlowe = [int(i) for i in prawidlowe]

    pytanie = PytanieWielokrotnegoWyboru(tresc, obraz, odpowiedzi, prawidlowe)
    print(pytanie.tresc)
    print(pytanie.odpowiedzi)
    odp = input("Podaj indeksy prawidłowych odpowiedzi rozdzielowne spacją: ")
    odp = odp.split(' ')
    odp = [int(i) for i in odp]

    if pytanie.sprawdz(odp):
        print("Odpowiedź prawidłowa")
    else:
        print("Odpowiedź nie prawidłowa")
if __name__ == '__main__':
    main()