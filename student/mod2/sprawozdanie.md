# Moduł 2 – Analiza danych IoT (Zużycie energii)

## Cel

Celem zadania była analiza rzeczywistych danych z systemu IoT oraz identyfikacja zależności pomiędzy zużyciem energii a parametrami środowiskowymi.

## Opis danych

Wykorzystano zbiór danych zawierający:

* zużycie energii (Appliances)
* temperaturę w różnych pomieszczeniach (np. T1)
* wilgotność (RH_1)
* czas pomiaru (date)

Dane pochodzą z systemu inteligentnego domu i obejmują wiele dni pomiarów.

---

## Wykres 1 – Zużycie energii w czasie

![energy](energy_time.png)

Zużycie energii zmienia się dynamicznie w czasie i wykazuje liczne skoki.

---

## Wykres 2 – Średnie zużycie energii w ciągu dnia

![hour](energy_by_hour.png)

Widoczny jest wyraźny wzrost zużycia w określonych godzinach dnia, co może odpowiadać aktywności domowników.

---

## Wykres 3 – Temperatura vs zużycie energii

![temp](temp_vs_energy.png)

Nie występuje silna liniowa zależność, ale można zauważyć pewne skupienia wartości.

---

## Wykres 4 – Wilgotność vs zużycie energii

![hum](humidity_vs_energy.png)

Wilgotność ma ograniczony wpływ na zużycie energii, choć widać pewne trendy.

---

## Wykres 5 – Rozkład zużycia energii

![box](boxplot_energy.png)

Występują wartości odstające (outliers), co oznacza nagłe skoki zużycia energii.

---

## Analiza i wnioski

1. Zużycie energii nie jest stałe – występują duże wahania w czasie.
2. Największe zużycie energii występuje w określonych godzinach dnia (prawdopodobnie rano i wieczorem).
3. Temperatura ma ograniczony wpływ na zużycie energii – brak silnej korelacji liniowej.
4. Wilgotność również nie jest głównym czynnikiem wpływającym na zużycie.
5. Obecność wartości odstających sugeruje nagłe użycie urządzeń (np. piekarnik, pralka).
6. Dane IoT mogą być wykorzystane do optymalizacji zużycia energii i identyfikacji nieefektywności.

---

## Podsumowanie

Analiza danych IoT pozwala lepiej zrozumieć wzorce zużycia energii oraz wskazać potencjalne obszary optymalizacji w inteligentnych domach.
