# Zapisanie kodu do pliku app.py (użyteczne bezpośrednio w środowisku Colab do pobrania)
with open('app.py', 'w', encoding='utf-8') as f:
    f.write('''import streamlit as st
import matplotlib.pyplot as plt
from matplotlib.patches import (
    Circle, Ellipse, Rectangle, Polygon, Arc
)
import random

# Ustawienia strony Streamlit
st.set_page_config(
    page_title="Interaktywny Święty Mikołaj",
    page_icon="🎅",
    layout="centered"
)

st.title("🎅 Interaktywny Święty Mikołaj 🎅")
st.write("Dostosuj wygląd sceny świątecznej za pomocą panelu bocznego po lewej stronie!")

# --- PANEL BOCZNY (KONTROLA) ---
st.sidebar.header("Ustawienia sceny")

# 1. Zmiana koloru skóry
skin_color = st.sidebar.color_picker("Wybierz kolor skóry Mikołaja", "#f5bd91")

# 2. Zmiana liczby prezentów
num_gifts = st.sidebar.slider("Liczba prezentów", min_value=0, max_value=10, value=3)

# --- GENEROWANIE RYSUNKU ---
fig, ax = plt.subplots(figsize=(12, 12))
ax.set_xlim(0, 16)
ax.set_ylim(0, 16)
ax.set_aspect('equal')
ax.set_facecolor('#142d52')
fig.patch.set_facecolor('#142d52')
ax.axis('off')

# Funkcje pomocnicze
def circle(x, y, r, color, edge=None, lw=1):
    ax.add_patch(Circle((x, y), r, facecolor=color,
                        edgecolor=edge or color, linewidth=lw))

def ellipse(x, y, w, h, color, angle=0):
    ax.add_patch(Ellipse((x, y), w, h, angle=angle,
                         facecolor=color, edgecolor='none'))

def polygon(points, color, edge=None, lw=1):
    ax.add_patch(Polygon(points, closed=True, facecolor=color,
                         edgecolor=edge or color, linewidth=lw))

# Tło nocne
ax.add_patch(Rectangle((0, 0), 16, 16, color='#142d52'))

# Księżyc
circle(13.5, 13.5, 1.0, '#ffe8a3')
circle(13.9, 13.8, 0.85, '#142d52')

# Gwiazdy
random.seed(15)
for i in range(90):
    x = random.uniform(0.3, 15.7)
    y = random.uniform(8, 15.5)
    circle(x, y, random.uniform(0.025, 0.07), '#fff4c2')

# Płatki śniegu
for i in range(120):
    x = random.uniform(0, 16)
    y = random.uniform(0, 15)
    circle(x, y, random.uniform(0.025, 0.065), 'white')

# Śnieg na ziemi
ellipse(8, 0.2, 19, 1.5, '#f5fbff')

# Choinki w tle
def tree(x, y, size):
    ax.add_patch(Rectangle((x-0.12*size, y), 0.24*size,
                           0.8*size, color='#70452c'))
    polygon([(x, y+3*size),
             (x-1.0*size, y+1.6*size),
             (x+1.0*size, y+1.6*size)], '#176344')
    polygon([(x, y+2.5*size),
             (x-0.8*size, y+1.2*size),
             (x+0.8*size, y+1.2*size)], '#218354')
    polygon([(x, y+1.9*size),
             (x-0.6*size, y+0.8*size),
             (x+0.6*size, y+0.8*size)], '#2b9860')
    circle(x, y+3.05*size, 0.13*size, 'gold')

tree(1.3, 0.7, 1.3)
tree(14.5, 0.7, 1.3)
tree(2.5, 5, 0.65)
tree(13.5, 5, 0.7)

# Mikołaj - nogi
ellipse(6.2, 1.5, 1.2, 1.5, '#25252a')
ellipse(9.0, 1.5, 1.2, 1.5, '#25252a')
ellipse(6.1, 0.9, 1.8, 0.7, '#171719')
ellipse(9.1, 0.9, 1.8, 0.7, '#171719')

# Czerwony płaszcz
ellipse(7.6, 4.5, 5.2, 6.0, '#c90026')
ellipse(7.6, 4.2, 4.6, 5.6, '#e0002b')

# Futrzane wykończenie płaszcza
ellipse(7.6, 2.0, 4.8, 0.7, 'white')
ellipse(5.4, 4.5, 0.65, 4.4, 'white')
ellipse(9.8, 4.5, 0.65, 4.4, 'white')

# Pasek i klamra
ax.add_patch(Rectangle((5.4, 4.2), 4.4, 0.55, color='#252525'))
ax.add_patch(Rectangle((7.1, 4.1), 1.0, 0.75,
                       facecolor='#f6bd36',
                       edgecolor='#8b5b12', linewidth=3))
ax.add_patch(Rectangle((7.35, 4.3), 0.5, 0.35,
                       facecolor='#252525'))

# Guziki
for yy in [5.3, 6.1, 6.9]:
    circle(7.6, yy, 0.13, '#ffd34e')

# Ręce
ellipse(5.1, 5.4, 1.25, 3.5, '#d90029', angle=25)
ellipse(10.1, 5.4, 1.25, 3.5, '#d90029', angle=-25)

# Mankiety
ellipse(4.6, 3.9, 1.2, 0.6, 'white', angle=25)
ellipse(10.6, 3.9, 1.2, 0.6, 'white', angle=-25)

# Rękawiczki
circle(4.4, 3.3, 0.55, skin_color)
circle(10.8, 3.3, 0.55, skin_color)

# Głowa
circle(7.6, 10.0, 1.9, skin_color)

# Uszy
circle(5.75, 9.9, 0.4, skin_color)
circle(9.45, 9.9, 0.4, skin_color)

# Czapka
polygon([(5.7, 11.1), (6.4, 14.1),
         (9.4, 11.7), (9.5, 11.1)], '#c90026')

# Czapka - futerko
ellipse(7.6, 11.15, 4.0, 0.65, 'white')

# Pompon
circle(6.35, 14.0, 0.43, 'white')

# Twarz
circle(6.9, 10.2, 0.12, '#272020')
circle(8.3, 10.2, 0.12, '#272020')

# Brwi
ellipse(6.9, 10.55, 0.65, 0.2, 'white')
ellipse(8.3, 10.55, 0.65, 0.2, 'white')

# Nos
circle(7.6, 9.75, 0.28, '#df755d')

# Broda
ellipse(7.6, 8.5, 3.0, 2.6, 'white')
for x, y, r in [
    (6.3, 8.7, 0.65), (8.9, 8.7, 0.65),
    (6.6, 7.9, 0.7), (8.6, 7.9, 0.7),
    (7.6, 7.5, 0.8), (7.6, 8.6, 0.8)
]:
    circle(x, y, r, 'white')

# Wąsy
ellipse(6.95, 9.35, 1.1, 0.48, 'white', angle=15)
ellipse(8.25, 9.35, 1.1, 0.48, 'white', angle=-15)

# Uśmiech
ax.add_patch(Arc((7.6, 9.5), 0.8, 0.4,
                 theta1=200, theta2=340,
                 color='#8b382d', linewidth=2))

# Worek prezentów po prawej stronie
ellipse(12.0, 4.0, 2.7, 3.7, '#9b5428')
ellipse(12.0, 5.7, 2.1, 0.7, '#b66c36')

# Worek - sznurek
ax.add_patch(Arc((12, 5.8), 1.5, 0.6,
                 theta1=0, theta2=180,
                 color='#f7d36b', linewidth=5))

# Kokarda worka
ellipse(11.55, 5.9, 0.8, 0.4, '#ffd34e', angle=25)
ellipse(12.45, 5.9, 0.8, 0.4, '#ffd34e', angle=-25)
circle(12, 5.9, 0.18, '#d99424')

# Prezenty (Dynamiczne generowanie na podstawie suwaka)
def gift(x, y, color, size):
    ax.add_patch(Rectangle((x, y), size, size*0.8,
                           facecolor=color, edgecolor='white', linewidth=2))
    ax.add_patch(Rectangle((x+size*0.43, y), size*0.14,
                           size*0.8, color='gold'))
    ax.add_patch(Rectangle((x, y+size*0.35), size,
                           size*0.12, color='gold'))
    ellipse(x+size*0.4, y+size*0.9, size*0.4,
            size*0.2, 'gold')
    ellipse(x+size*0.6, y+size*0.9, size*0.4,
            size*0.2, 'gold')

# Predefiniowana pula możliwych lokacji i kolorów prezentów
possible_gifts = [
    (3.1, 1.0, '#168b58', 1.2),   # pod lewą choinką
    (10.5, 1.0, '#d62d42', 1.2),  # obok worka 1
    (11.8, 1.0, '#397bc2', 0.9),  # obok worka 2
    (1.5, 0.8, '#8e44ad', 1.0),   # pod lewą dużą choinką
    (13.2, 0.8, '#e67e22', 1.1),  # pod prawą choinką
    (4.5, 0.8, '#f1c40f', 0.8),   # bliżej Mikołaja z lewej
    (10.0, 0.9, '#1abc9c', 0.95), # bliżej worka
    (12.8, 1.1, '#e74c3c', 0.7),  # mały prezencik
    (0.5, 0.7, '#2c3e50', 1.05),  # w lewym rogu
    (14.8, 0.7, '#27ae60', 1.0),  # w prawym rogu
]

# Rysowanie tylko wybranej liczby prezentów
for i in range(min(num_gifts, len(possible_gifts))):
    g_x, g_y, g_col, g_size = possible_gifts[i]
    gift(g_x, g_y, g_col, g_size)

# Świąteczny napis
ax.text(7.6, 15.1, 'WESOŁYCH ŚWIĄT!',
        fontsize=25, color='#ffe49b',
        ha='center', weight='bold')

ax.text(7.6, 0.15, 'HO HO HO!',
        fontsize=17, color='#c90026',
        ha='center', weight='bold')

# Wyświetlenie wykresu w Streamlit
st.pyplot(fig)
''')
