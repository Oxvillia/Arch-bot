import streamlit as st
import base64

st.set_page_config(page_title="Arch-Bot", page_icon="📐", layout="centered")

def get_base64_of_bin_file(bin_file):
    with open(bin_file, 'rb') as f:
        data = f.read()
    return base64.b64encode(data).decode()

# --- STYLIZACJA UI ---
try:
    bin_str = get_base64_of_bin_file('Obrazy/backround.jpg') #
    st.markdown(f'''
    <style>
    .stApp {{
        background-image: url("data:image/jpg;base64,{bin_str}");
        background-attachment: fixed;
        background-size: cover;
    }}
    .stChatMessage {{ 
        border-radius: 15px; 
        border: 1px solid #555555; 
        background-color: rgba(15, 15, 15, 0.85) !important; 
        margin-bottom: 20px;
        padding: 15px;
    }}
    .stChatMessage p, .stChatMessage h1, .stChatMessage h2, .stChatMessage h3, .stChatMessage li, .stChatMessage span {{
        color: #ffffff !important;
    }}
    .stChatInputContainer {{ background-color: rgba(255, 255, 255, 0.15); border-radius: 10px; }}
    h1 {{ color: #ffffff; text-shadow: 2px 2px 5px #000000; }}
    </style>
    ''', unsafe_allow_html=True)
except Exception:
    pass

# --- BAZA WIEDZY ---
STYL_INFO = {
    "Nowoczesny": {"opis": "Cenisz ład i luksusową prostotę. Twoje wnętrze będzie eleganckie i ponadczasowe.", "img": "Obrazy/nowoczesny.jpg"},
    "Rustykalny": {"opis": "Twoje serce bije dla natury. Drewno z duszą i sielski spokój to Twój azyl.", "img": "Obrazy/rustykalny.jpg"},
    "Loft": {"opis": "Lubisz surowy, wielkomiejski klimat. Odsłonięta cegła i beton to podstawa.", "img": "Obrazy/loft.jpg"},
    "Industrialny": {"opis": "Cenisz fabryczny charakter. Metal i widoczne instalacje nadają wnętrzu pazur.", "img": "Obrazy/industrialny.jpg"},
    "Boho": {"opis": "Jesteś wolnym duchem! Twoje wnętrze wypełnią rośliny i artystyczna swoboda.", "img": "Obrazy/boho.jpg"}
}

# --- KONFIGURACJA PYTAŃ I PUNKTACJI ---
pytania = [
    {"p": "Po wejściu do domu chcesz poczuć przede wszystkim:", "o": {"A": "Spokój i naturę", "B": "Energię i luksus", "C": "Ciepło i przytulność", "D": "Surowość i wolność", "E": "Artystyczny nieład"}, "punkty": {"A": "Rustykalny", "B": "Nowoczesny", "C": "Rustykalny", "D": "Loft", "E": "Boho"}},
    {"p": "Jakie kolory dominują w Twojej wymarzonej przestrzeni?", "o": {"A": "Beże i szałwia", "B": "Biel i czerń", "C": "Drewno i kremy", "D": "Antracyt i miedź", "E": "Mix i wzory"}, "punkty": {"A": "Boho", "B": "Nowoczesny", "C": "Rustykalny", "D": "Industrialny", "E": "Boho"}},
    {"p": "Jaki materiał wykończeniowy najbardziej do Ciebie przemawia?", "o": {"A": "Jasny kamień", "B": "Marmur", "C": "Surowe drewno", "D": "Beton / Granit", "E": "Mozaika"}, "punkty": {"A": "Nowoczesny", "B": "Nowoczesny", "C": "Rustykalny", "D": "Loft", "E": "Boho"}},
    {"p": "Wybierając podłogę, skłaniasz się ku:", "o": {"A": "Jasnym deskom", "B": "Gładkim płytkom", "C": "Jodełce", "D": "Mikrocementowi", "E": "Patchworkowi"}, "punkty": {"A": "Boho", "B": "Nowoczesny", "C": "Rustykalny", "D": "Industrialny", "E": "Boho"}},
    {"p": "Jaki kolor armatury najbardziej Ci się podoba?", "o": {"A": "Szczotkowany nikiel", "B": "Złoto / Chrom", "C": "Miedź / Mosiądz", "D": "Matowa czerń", "E": "Biała / Pastelowa"}, "punkty": {"A": "Nowoczesny", "B": "Nowoczesny", "C": "Rustykalny", "D": "Loft", "E": "Boho"}},
    {"p": "Fronty meblowe w Twojej kuchni powinny być:", "o": {"A": "Proste drewniane", "B": "Gładkie matowe", "C": "Frezowane ramki", "D": "Ciemne z metalem", "E": "Rattanowe"}, "punkty": {"A": "Nowoczesny", "B": "Nowoczesny", "C": "Rustykalny", "D": "Industrialny", "E": "Boho"}},
    {"p": "Roślinność w Twoim wnętrzu to:", "o": {"A": "Miejska dżungla", "B": "Jedna designerska", "C": "Suszone trawy", "D": "Brak roślin", "E": "Zwisające makramy"}, "punkty": {"A": "Boho", "B": "Nowoczesny", "C": "Rustykalny", "D": "Loft", "E": "Boho"}},
    {"p": "Jakie oświetlenie widzisz w swojej głównej przestrzeni?", "o": {"A": "Plecionka / Bambus", "B": "Szklane kule", "C": "Ceramiczne klosze", "D": "Gołe żarówki Edison", "E": "Abażury z frędzlami"}, "punkty": {"A": "Boho", "B": "Nowoczesny", "C": "Rustykalny", "D": "Loft", "E": "Boho"}}
]

# --- LOGIKA APLIKACJI ---
if "step" not in st.session_state:
    st.session_state.step = 0
    st.session_state.punkty = {"Nowoczesny": 0, "Rustykalny": 0, "Loft": 0, "Boho": 0, "Industrialny": 0}
    st.session_state.historia = [{"role": "assistant", "content": "Witaj! Jestem Arch-Botem. Razem znajdziemy Twój styl. Wpisz **start**, aby zacząć!"}]

st.title("Arch-Bot: Personalizacja Wnętrz 🏛️")

for msg in st.session_state.historia:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])
        if "img" in msg:
            # Trik z kolumnami, aby wyśrodkować i zabezpieczyć grafikę
            col1, col2, col3 = st.columns([0.05, 0.9, 0.05])
            with col2:
                st.image(msg["img"], caption=msg["caption"], use_container_width=True)

# PASEK POSTĘPU
progres_val = min(st.session_state.step / len(pytania), 1.0)
st.write(f"Postęp: {int(progres_val * 100)}%")
st.progress(progres_val)

user_input = st.chat_input("Twoja odpowiedź (A-E)...")

if user_input:
    st.session_state.historia.append({"role": "user", "content": user_input})
    inp = user_input.upper().strip()

    if st.session_state.step == 0:
        if inp == "START":
            st.session_state.step = 1
            q = pytania[0]
            txt = f"### Pytanie 1 z 8\n\n{q['p']}\n\n"
            for k, v in q['o'].items(): txt += f"**{k}** — {v}\n\n"
            st.session_state.historia.append({"role": "assistant", "content": txt})
            st.rerun()
        else:
            st.session_state.historia.append({"role": "assistant", "content": "Wpisz **start**!"})
            st.rerun()

    elif st.session_state.step <= len(pytania):
        if inp in ["A", "B", "C", "D", "E"]:
            # Precyzyjne naliczanie punktów na podstawie mapy pytania
            styl = pytania[st.session_state.step - 1]["punkty"][inp]
            st.session_state.punkty[styl] += 1
            
            if st.session_state.step < len(pytania):
                q = pytania[st.session_state.step]
                txt = f"### Pytanie {st.session_state.step + 1} z 8\n\n{q['p']}\n\n"
                for k, v in q['o'].items(): txt += f"**{k}** — {v}\n\n"
                st.session_state.historia.append({"role": "assistant", "content": txt})
                st.session_state.step += 1
                st.rerun()
            else:
                # Wyświetlenie wyniku z bezpiecznym wyświetlaniem obrazu
                wynik = max(st.session_state.punkty, key=st.session_state.punkty.get)
                info = STYL_INFO[wynik]
                res_txt = f"## Twój styl to {wynik.upper()}! 🏷️\n\n{info['opis']}"
                st.session_state.historia.append({"role": "assistant", "content": res_txt, "img": info['img'], "caption": f"Moodboard: {wynik}"})
                st.session_state.step += 1
                st.balloons()
                st.rerun()
        else:
            st.session_state.historia.append({"role": "assistant", "content": "Wybierz A, B, C, D lub E! 🛋️"})
            st.rerun()