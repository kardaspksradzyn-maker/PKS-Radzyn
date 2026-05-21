from PIL import Image, ImageDraw, ImageFont

def generuj_grafike_paliwa(data_tekst, cena_tekst):
    # 1. Otwarcie szablonu
    try:
        img = Image.open("szablon.jpg")
    except FileNotFoundError:
        print("Błąd: Nie znaleziono pliku szablon.jpg w folderze.")
        return

    draw = ImageDraw.Draw(img)
    
    # 2. Konfiguracja kolorów i czcionek
    # Kolor zielony (neonowy) z grafiki: ok. (100, 255, 170)
    kolor_tekstu = (117, 250, 186)
    
    # Uwaga: Musisz mieć pliki czcionek .ttf w folderze ze skryptem
    # Do ceny polecam czcionkę typu 'Digital-7' lub 'DS-Digital'
    # Do daty standardowy bezszeryfowy font (np. Arial)
    try:
        font_cena = ImageFont.truetype("digital-7.ttf", 330)
        font_data = ImageFont.truetype("arial.ttf", 35)
        font_dzien = ImageFont.truetype("arialbd.ttf", 55) # Pogrubiony
    except:
        print("Używam czcionki domyślnej (zainstaluj fonty .ttf dla lepszego efektu)")
        font_cena = font_data = font_dzien = ImageFont.load_default()

    # 3. Zakrywanie starych danych (opcjonalnie - można nałożyć czarny prostokąt)
    # draw.rectangle([lewo, góra, prawo, dół], fill="black")
    
    # 4. Wypisywanie nowych danych
    # Pozycje są orientacyjne, dostosuj je do swojej grafiki
    draw.text((70, 55), "WTOREK", font=font_dzien, fill=kolor_tekstu)
    draw.text((65, 115), "18 MAJA 2026", font=font_data, fill=kolor_tekstu)
    
    # Cena na środku ramki
    draw.text((110, 550), "6.64", font=font_cena, fill=kolor_tekstu)

    # 5. Zapis wyniku
    img.save("gotowa_grafika.jpg")
    print("Grafika została wygenerowana jako gotowa_grafika.jpg")

# PRZYKŁAD UŻYCIA:
generuj_grafike_paliwa("16 MAJA 2026", "6,64")