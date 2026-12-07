OPIS PROGRAMU PROJEKTU ZALICZENIOWEGO PD5609 WERSJA PODSTAWOWA
==============================================================

Co robi program?
================
Program czyta sekwencje DNA z pliku sekwencje.fasta, dokłada do nich sekwencję wpisaną przez użytkownika, liczy dla każdej wybrane parametry, usuwa powtórzenia
i błędne sekwencje (zawierające znaki inne niż ATCG), a na koniec pokazuje wyniki w tabeli i na wykresach.


Plik sekwencje.fasta
====================
W pliku są sekwencje DNA. Każda zajmuje dwie linijki:
  - pierwsza zaczyna się od ">" i zawiera nazwę (typowy format .fasta),
  - druga to sama sekwencja (w poprawnych litery A, T, G, C).
Część sekwencji się powtarza, a część ma błędne znaki (np. cyfry).
Program je znajduje i usuwa.


Klasa Sekwencja
===============
Każda sekwencja z pliku staje się osobnym obiektem klasy Sekwencja.
Obiekt pamięta:
  - nazwę,
  - sekwencję w uppercase,
  - długość, czyli liczbę liter w str,
  - zawartość GC, czyli ile procent liter to G i C,
  - czy sekwencja jest poprawna, czyli czy ma tylko litery A, T, G, C.
Wszystko to obiekt liczy sam w chwili, gdy jest wywoływany.


Wczytanie pliku
===============
Funkcja otwiera plik i czyta go linijka po linijce. Linijka z ">" to nazwa (Co wynika z formatu .txt),
a linijki pod nią to sekwencja. Z każdej pary robi obiekt Sekwencja
i dodaje go do listy.
Jeśli pliku nie ma, program nie kończy się błędem, tylko wypisuje komunikat
o braku pliku poprzez try-except.


Sekwencja użytkownika
=====================
Program pyta o nazwę i sekwencję. Robi z nich obiekt Sekwencja i dopisuje
je na końcu pliku sekwencje.txt (plik nie jest nadpisywany, tylko
uzupełniany poprzez append()). Jeśli sekwencja ma błędne znaki, program o tym ostrzega.
Przy każdym uruchomieniu w pliku przybywa jedna unikalna sekwencja (weryfikuje czy drugi raz dodano tę samą nazwę + sekwencję).


Wypisanie parametrów
====================
Pętla przechodzi przez wszystkie sekwencje i dla każdej wypisuje nazwę,
długość, zawartość GC i to, czy jest poprawna.


Słownik i tabela
================
Program robi słownik: nazwa sekwencji -> sekwencja.
Ze słownika tworzy tabelę (DataFrame z pandas). Każdy wiersz to jedna
sekwencja, a kolumny to: nazwa, sekwencja, długość, liczba liter A, T, G, C,
zawartość GC i czy sekwencja jest poprawna (boolean).


Czyszczenie danych
==================
Program usuwa z tabeli:
  - powtórki – jeśli dwie sekwencje są takie same, zostaje tylko pierwsza,
  - błędne sekwencje – takie, które nie są poprawne.
Potem wypisuje, ile sekwencji zostało, i pokazuje gotową tabelę.


Wykresy
=======
Program rysuje trzy wykresy w jednym oknie. Na każdym jeden słupek
to jedna sekwencja:
  1. długość każdej sekwencji,
  2. zawartość GC w każdej sekwencji, z przerywaną linią średniej,
  3. skład nukleotydów w każdej sekwencji – słupek podzielony na kolory
     A, T, G, C, więc widać, ile jest każdej litery.
Wykresy zapisują się też do pliku wizualizacje.svg.
Wykres rozkładu długości
========================
Potem program rysuje w osobnym oknie wykres ramka-wąsy z rozkładem
długości sekwencji. Ramka pokazuje, gdzie mieści się środkowa połowa
długości, a kreska w środku to mediana. Na wykres nałożone są kropki –
każda kropka to jedna sekwencja. Ten wykres zapisuje się do pliku
rozklad_dlugosci.svg.



Funkcja main
============
Uruchamia wszystko po kolei:
wczytanie pliku -> sekwencja użytkownika -> parametry -> słownik i tabela
-> czyszczenie -> tabela wynikowa -> wykresy.


Jak uruchomić?
==============
1. Zainstaluj biblioteki: pandas, matplotlib, time, numpy
2. Plik sekwencje.txt musi leżeć w tym samym katalogu co program.
3. Uruchom projekt.py
4. Wpisz nazwę i sekwencję, gdy program o nie zapyta lub dwukrotnie kliknij enter.
