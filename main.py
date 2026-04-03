import requests
import pandas as pd
import folium
from folium import plugins 
from folium.plugins import HeatMap
from datetime import datetime

# --- CONFIGURACIÓN DE ACCESO ---
API_KEY = "2d1f28d5ead79fb50698c57b8f5290cb"

# Nombres limpios y profesionales bajo el ecosistema SIRIUS
PUNTOS_MONITOREO = [
    {"name": "Veracruz", "lat": 19.1738, "lon": -96.1342, "u": "SIRIUS: Nodo Golfo", "casos": 6},
    {"name": "Lagos de Moreno", "lat": 21.3533, "lon": -101.9150, "u": "SIRIUS: Nodo Bajío", "casos": 0},
    {"name": "Tamazunchale", "lat": 21.2583, "lon": -98.7881, "u": "SIRIUS: Nodo Huasteca", "casos": 3},
    {"name": "Tuxtla Gutierrez", "lat": 16.7500, "lon": -93.1167, "u": "SIRIUS: Nodo Chiapas", "casos": 1},
    {"name": "Torreon", "lat": 25.5439, "lon": -103.4190, "u": "SIRIUS: Nodo Laguna", "casos": 0},
    {"name": "Villahermosa", "lat": 17.9892, "lon": -92.9475, "u": "SIRIUS: Nodo Tabasco", "casos": 0},
    {"name": "Hermosillo", "lat": 29.0730, "lon": -110.9559, "u": "SIRIUS: Nodo Sonora", "casos": 0},
    {"name": "Tizimin", "lat": 21.1422, "lon": -88.1464, "u": "SIRIUS: Nodo Yucatán", "casos": 0}
]

def obtener_clima_pro(ciudad):
    url = f"http://api.openweathermap.org/data/2.5/weather?q={ciudad},MX&appid={API_KEY}&units=metric"
    try:
        r = requests.get(url, timeout=5).json()
        return r['main']['temp'], r['main']['humidity']
    except: return 25.0, 50.0

def ejecutar_sirius_v12_final():
    mapa = folium.Map(
        location=[23.6, -102.5], 
        zoom_start=5, 
        tiles=None,
        zoom_control=True
    )

    folium.TileLayer(
        tiles="https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}",
        attr="SIRIUS Geospatial Data | Esri",
        name="SIRIUS Satelital",
        control=False 
    ).add_to(mapa)

    # --- CSS: ESTÉTICA DE TERMINAL SIRIUS ---
    estilo_css = """
    <style>
        /* Buscador Centrado */
        .leaflet-control-geocoder input {
            border: none !important;
            padding: 0 15px !important;
            height: 34px !important;
            line-height: 34px !important;
            font-size: 13px !important;
            font-family: 'Segoe UI', sans-serif !important;
            border-radius: 20px !important;
            width: 100% !important;
        }

        .leaflet-control-geocoder { 
            margin-top: 10px !important;
            margin-right: 75px !important; 
            border-radius: 20px !important; 
            border: 2px solid #3498db !important;
            width: 230px !important;
            background: white !important;
            z-index: 1000 !important;
        }
        
        .leaflet-control-geocoder-icon { display: none !important; }

        /* Atribución Discreta */
        .leaflet-control-attribution {
            position: fixed !important;
            bottom: 5px !important;
            left: 5px !important;
            font-size: 8px !important;
            background: rgba(0,0,0,0.4) !important;
            color: rgba(255,255,255,0.7) !important;
            padding: 2px 6px !important;
            border-radius: 4px !important;
        }

        /* Filtros Dark Slim */
        .leaflet-control-layers {
            background: rgba(15, 15, 15, 0.95) !important;
            color: white !important;
            border-radius: 12px !important;
            padding: 10px !important;
            font-family: 'Segoe UI', sans-serif;
            font-size: 11px !important;
        }

        /* Pop-up Elite SIRIUS */
        .leaflet-popup-content-wrapper { border-radius: 18px !important; width: 270px !important; }
        .leaflet-popup-content { margin: 0 !important; width: 270px !important; }
        .power-bar { height: 6px; background: #eee; border-radius: 3px; margin-top: 4px; overflow: hidden; }
        .power-fill { height: 100%; border-radius: 3px; transition: width 1.2s ease-in-out; }
    </style>
    """
    mapa.get_root().header.add_child(folium.Element(estilo_css))

    # Capas de datos
    g_alto = folium.FeatureGroup(name="🔴 Crítico").add_to(mapa)
    g_medio = folium.FeatureGroup(name="🟠 Preventivo").add_to(mapa)
    g_bajo = folium.FeatureGroup(name="🟢 Estable").add_to(mapa)
    g_radar_t = folium.FeatureGroup(name="🔥 Térmico", show=False).add_to(mapa)
    g_radar_h = folium.FeatureGroup(name="💧 Humedad", show=False).add_to(mapa)

    datos_t, datos_h = [], []

    for p in PUNTOS_MONITOREO:
        temp, hum = obtener_clima_pro(p['name'])
        casos = p['casos']
        
        color, hex_c, desc = 'green', '#2ecc71', "SITUACIÓN ESTABLE"
        if casos >= 4 or temp >= 31:
            color, hex_c, desc = 'red', '#e74c3c', "ALERTA TÉCNICA"
        elif temp >= 28 or casos > 0:
            color, hex_c, desc = 'orange', '#f39c12', "MONITOREO ACTIVO"

        datos_t.append([p['lat'], p['lon'], temp/45])
        datos_h.append([p['lat'], p['lon'], hum/100])

        html_popup = f"""
        <div style="width: 270px; font-family: 'Segoe UI', sans-serif;">
            <div style="background: {hex_c}; padding: 12px 18px; color: white;">
                <h4 style="margin: 0; font-size: 17px; font-weight: 800; letter-spacing: 0.5px;">{p['name'].upper()}</h4>
                <span style="font-size: 9px; opacity: 0.8;">{p['u']}</span>
            </div>
            <div style="padding: 15px; background: white;">
                <div style="display: flex; justify-content: space-between; margin-bottom: 15px;">
                    <div style="text-align: center; flex: 1;">
                        <b style="font-size: 15px;">{temp}°</b><br><span style="font-size: 8px; color: #999;">TEMP</span>
                        <div class="power-bar"><div class="power-fill" style="width:{(temp/45)*100}%; background:#e74c3c;"></div></div>
                    </div>
                    <div style="text-align: center; flex: 1; border-left: 1px solid #eee; border-right: 1px solid #eee; margin: 0 10px;">
                        <b style="font-size: 15px;">{hum}%</b><br><span style="font-size: 8px; color: #999;">HUM</span>
                        <div class="power-bar"><div class="power-fill" style="width:{hum}%; background:#3498db;"></div></div>
                    </div>
                    <div style="text-align: center; flex: 1;">
                        <b style="font-size: 15px;">{casos}</b><br><span style="font-size: 8px; color: #999;">STATUS</span>
                        <div class="power-bar"><div class="power-fill" style="width:{(casos/8)*100}%; background:#f1c40f;"></div></div>
                    </div>
                </div>
                <div style="background: #f8f9fa; padding: 10px; border-radius: 10px; border-left: 4px solid {hex_c};">
                    <span style="font-size: 11px; color: #333; font-weight: 600;">Diagnóstico: "{desc}"</span>
                </div>
            </div>
        </div>
        """

        capa = g_alto if color == 'red' else (g_medio if color == 'orange' else g_bajo)
        folium.Marker(
            [p['lat'], p['lon']],
            popup=folium.Popup(html_popup, max_width=270),
            icon=folium.Icon(color=color, icon='info-sign')
        ).add_to(capa)

    HeatMap(datos_t, radius=20, blur=15, gradient={0.4:'yellow', 0.8:'red'}).add_to(g_radar_t)
    HeatMap(datos_h, radius=20, blur=15, gradient={0.4:'cyan', 0.8:'blue'}).add_to(g_radar_h)

    # Controles
    plugins.Geocoder(add_marker=False, placeholder="Localizar Punto...").add_to(mapa)
    plugins.LocateControl(position='topleft').add_to(mapa)
    plugins.Fullscreen(position='topleft').add_to(mapa)
    folium.LayerControl(collapsed=False, position='bottomright').add_to(mapa)

    mapa.save("SIRIUS_v12_FINAL.html")
    print("\n✅ MAPA SIRIUS 100% CORRECTO: SIRIUS_v12_FINAL.html")

if __name__ == "__main__":
    ejecutar_sirius_v12_final()