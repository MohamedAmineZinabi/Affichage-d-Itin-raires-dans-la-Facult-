import streamlit as st
import openrouteservice
import folium
from streamlit_folium import st_folium

# Clé API ORS
API_KEY = "eyJvcmciOiI1YjNjZTM1OTc4NTExMTAwMDFjZjYyNDgiLCJpZCI6IjRiNzU3MGNlZWIzMTZmZmVhNThlZjE5YjY0MmU0NjJkOGI5ZjhlMjczNjYyMjgwM2Q1OWEyOTg0IiwiaCI6Im11cm11cjY0In0="
client = openrouteservice.Client(key=API_KEY)

# Points disponibles
locations = {
    1: ("Amphi 1", (-9.544949222455184, 30.407851727101)),
    2: ("Amphi 2", (-9.545204346315627, 30.407664807421277)),
    3: ("Amphi 3", (-9.54503491386736, 30.4070093242606)),
    4: ("Amphi 4", (-9.544606491835518, 30.406984273857308)),
    5: ("Amphi 5", (-9.544550821184396, 30.407600094304712)),
    6: ("Amphi 6", (-9.545041640420676, 30.40560603971225)),
    7: ("Amphi 7", (-9.54437261861907, 30.40550860696567)),
    8: ("Département biologie", (-9.544260517558289, 30.407428659666635)),
    9: ("Administration", (-9.544717944116373, 30.407959384668175)),
    10: ("Buvette", (-9.545464595553778, 30.40796469189983)),
    11: ("Mosquée", (-9.54572715429564, 30.407955846507402)),
    12: ("Département géologie", (-9.545515876551018, 30.407515344945136)),
    13: ("Département physique", (-9.545249215328813, 30.407290670694547)),
    14: ("Bibliothèque", (-9.544879992090575, 30.40647157828271)),
    15: ("Département informatique", (-9.544843069765498, 30.405963843683534)),
    16: ("Département chimie", (-9.544250261351229, 30.40716860336065)),
    17: ("Centre de recherche scientifique", (-9.545140499590323, 30.405406570964903))
}

st.title("🚶‍♂️ Itinéraire dans la faculté")

# Initialiser session_state
if "show_route" not in st.session_state:
    st.session_state.show_route = False

# Sélection des lieux
start_choice = st.selectbox("Choisissez le point de départ :", [f"{k} - {v[0]}" for k, v in locations.items()])
end_choice = st.selectbox("Choisissez le point d'arrivée :", [f"{k} - {v[0]}" for k, v in locations.items()])

# Extraction des index
start_index = int(start_choice.split(" - ")[0])
end_index = int(end_choice.split(" - ")[0])

# Bouton
if st.button("Afficher l'itinéraire"):
    st.session_state.show_route = True  # garder l'état activé

if st.session_state.show_route:
    try:
        start_name, start_coords = locations[start_index]
        end_name, end_coords = locations[end_index]

        # Calcul itinéraire
        route = client.directions(
            coordinates=[start_coords, end_coords],
            profile='foot-walking',
            format='geojson'
        )

        route_coords = route['features'][0]['geometry']['coordinates']
        route_latlng = [(coord[1], coord[0]) for coord in route_coords]

        # Carte Folium
        m = folium.Map(location=[start_coords[1], start_coords[0]], zoom_start=18)

        # Marqueurs
        folium.Marker([start_coords[1], start_coords[0]], 
                      popup=f"Départ : {start_name}", 
                      icon=folium.Icon(color="blue")).add_to(m)
        folium.Marker([end_coords[1], end_coords[0]], 
                      popup=f"Arrivée : {end_name}", 
                      icon=folium.Icon(color="green")).add_to(m)

        # Tracé itinéraire
        folium.PolyLine(route_latlng, color="red", weight=3, opacity=1).add_to(m)

        # Affichage Streamlit
        st_data = st_folium(m, width=700, height=500)

        # Distance + durée
        distance = route['features'][0]['properties']['segments'][0]['distance'] / 1000  # km
        duration = route['features'][0]['properties']['segments'][0]['duration'] / 60   # minutes

        st.success(f"Distance : {distance:.2f} km | Durée : {duration:.1f} minutes")

    except Exception as e:
        st.error(f"Erreur lors du calcul de l'itinéraire : {e}")
