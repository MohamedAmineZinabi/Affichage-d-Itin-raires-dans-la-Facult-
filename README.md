# 🚶‍♂️ Application d’Itinéraire dans la Faculté des sciences à Agadir

Cette application permet d’afficher un itinéraire **interactif** entre deux points prédéfinis de la faculté (amphis, départements, bibliothèque, etc.).  
Elle utilise **Streamlit** pour l’interface, **Folium** pour les cartes, et **OpenRouteService** pour le calcul des trajets piétons.

---

## ✨ Fonctionnalités

- Sélection du **point de départ** et du **point d’arrivée** depuis un menu déroulant.  
- Calcul automatique de l’itinéraire piéton via **OpenRouteService API**.  
- Affichage d’une **carte interactive** avec les marqueurs de départ et d’arrivée.  
- Tracé du chemin en rouge sur la carte.  
- Affichage de la **distance totale (en km)** et du **temps estimé (en minutes)**.  
- Interface simple et intuitive via **Streamlit**.

---

## 📦 Technologies utilisées

- [Streamlit](https://streamlit.io/) → Interface web interactive.  
- [Folium](https://python-visualization.github.io/folium/) → Génération de cartes interactives.  
- [OpenRouteService](https://openrouteservice.org/) → Calcul d’itinéraires piétons.  
- [streamlit-folium](https://github.com/randyzwitch/streamlit-folium) → Intégration des cartes Folium dans Streamlit.  

---

## ⚙️ Installation

1. Clonez ce dépôt :
   ```bash
   git clone https://github.com/ton-utilisateur/itineraire-faculte.git
   cd itineraire-faculte
