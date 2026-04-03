import folium

def generar_mapa_sirius(datos_municipios):
    # Centrado en México
    mapa = folium.Map(location=[23.6345, -102.5528], zoom_start=5, tiles="cartodbpositron")
    
    colores = {'ALTO': 'red', 'MEDIO': 'orange', 'BAJO': 'green'}
    
    for dato in datos_municipios:
        # Aquí simulamos coordenadas, pero en el futuro usaremos una lista real
        folium.CircleMarker(
            location=[dato['lat'], dato['lon']],
            radius=10,
            popup=f"Municipio: {dato['name']}\nRiesgo: {dato['riesgo']}",
            color=colores[dato['riesgo']],
            fill=True,
            fill_color=colores[dato['riesgo']]
        ).add_to(mapa)
    
    mapa.save('mapa_riesgo_sirius.html')
    print("🌍 Mapa interactivo generado como 'mapa_riesgo_sirius.html'")