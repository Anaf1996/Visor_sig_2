import os
import json
from PIL import Image
from PIL.ExifTags import TAGS, GPSTAGS

def get_exif_data(image):
    exif_data = {}
    try:
        info = image._getexif()
        if not info:
            return {}
        for tag, value in info.items():
            decoded = TAGS.get(tag, tag)
            if decoded == "GPSInfo":
                gps_data = {}
                for t in value:
                    sub_decoded = GPSTAGS.get(t, t)
                    gps_data[sub_decoded] = value[t]
                exif_data["GPSInfo"] = gps_data
        return exif_data
    except:
        return {}

def convert_to_degrees(value):
    d = value[0][0] / value[0][1]
    m = value[1][0] / value[1][1]
    s = value[2][0] / value[2][1]
    return d + (m / 60.0) + (s / 3600.0)

def get_gps_coords(exif_data):
    if "GPSInfo" not in exif_data:
        return None
    gps_info = exif_data["GPSInfo"]

    try:
        lat = convert_to_degrees(gps_info["GPSLatitude"])
        if gps_info["GPSLatitudeRef"] != "N":
            lat = -lat

        lon = convert_to_degrees(gps_info["GPSLongitude"])
        if gps_info["GPSLongitudeRef"] != "E":
            lon = -lon

        return (lat, lon)
    except:
        return None

# Directorio de fotos
carpeta = 'fotos'
salida = []

for archivo in os.listdir(carpeta):
    if archivo.lower().endswith(".jpg"):
        ruta = os.path.join(carpeta, archivo)
        img = Image.open(ruta)
        exif = get_exif_data(img)
        coords = get_gps_coords(exif)
        if coords:
            salida.append({
                "archivo": f"{carpeta}/{archivo}",
                "lat": coords[0],
                "lng": coords[1]
            })

# Guardar como JSON
with open('fotos.json', 'w', encoding='utf-8') as f:
    json.dump(salida, f, indent=2)