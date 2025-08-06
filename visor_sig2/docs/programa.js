// Inicializa el mapa en Bogotá
const map = L.map('map').setView([4.7110, -74.0721], 13);

// Capa base
L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {
  attribution: '&copy; OpenStreetMap contributors'
}).addTo(map);

// Carga la ruta GPX
const gpx = new L.GPX('ruta.gpx', {
  async: true,
  marker_options: {
    startIconUrl: 'https://raw.githubusercontent.com/mpeterv/leaflet-gpx/master/pin-icon-start.png',
    endIconUrl: 'https://raw.githubusercontent.com/mpeterv/leaflet-gpx/master/pin-icon-end.png',
    shadowUrl: 'https://raw.githubusercontent.com/mpeterv/leaflet-gpx/master/pin-shadow.png'
  }
}).on('loaded', function(e) {
  map.fitBounds(e.target.getBounds());
}).addTo(map);

// Ícono de cámara para fotos
const iconoCamara = L.icon({
  iconUrl: 'https://cdn-icons-png.flaticon.com/512/685/685655.png',
  iconSize: [25, 25],
  iconAnchor: [12, 12],
  popupAnchor: [0, -12]
});

// Carga fotos desde fotos.json
fetch('fotos.json')
  .then(res => res.json())
  .then(fotos => {
    fotos.forEach(foto => {
      const marker = L.marker([foto.lat, foto.lng], { icon: iconoCamara }).addTo(map);
      marker.bindPopup(`<img src="${foto.archivo}" width="200px">`);
    });
  })
  .catch(err => {
    console.error("No se pudo cargar fotos.json", err);
  });