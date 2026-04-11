// Configuración
const API_BASE = (() => {
  const hostname = window.location.hostname;
  const protocol = window.location.protocol;
  const isVercel = hostname.endsWith('.vercel.app') || hostname === 'vercel.app';
  const isLocalhost = hostname === 'localhost' || hostname === '127.0.0.1';
  const isFileProtocol = protocol === 'file:';

  if (isVercel) {
    return '/api';
  }

  if (isLocalhost || isFileProtocol) {
    return 'http://localhost:5000/api';
  }

  // Fallback: si no es localhost ni Vercel, usar la ruta relativa a la misma aplicación
  return '/api';
})();

const SESSION_ID = 'session_' + Date.now();
let isLoading = false;

// Imagenes y recursos para autos y marcas
const vehicleImages = {
  "Toyota Corolla": "https://via.placeholder.com/400x240/0f172a/ffffff?text=Toyota+Corolla",
  "Honda Civic": "https://via.placeholder.com/400x240/1f2937/ffffff?text=Honda+Civic",
  "Hyundai Elantra": "https://via.placeholder.com/400x240/111827/ffffff?text=Hyundai+Elantra",
  "Nissan Altima": "https://via.placeholder.com/400x240/0b1120/ffffff?text=Nissan+Altima",
  "BMW 3 Series": "https://via.placeholder.com/400x240/0e2a47/ffffff?text=BMW+3+Series",
  "Mercedes-Benz C-Class": "https://via.placeholder.com/400x240/162238/ffffff?text=Mercedes+C-Class",
  "Toyota RAV4": "https://via.placeholder.com/400x240/1f2937/ffffff?text=Toyota+RAV4",
  "Honda CR-V": "https://via.placeholder.com/400x240/111827/ffffff?text=Honda+CR-V",
  "Hyundai Tucson": "https://via.placeholder.com/400x240/0f172a/ffffff?text=Hyundai+Tucson",
  "Jeep Wrangler": "https://via.placeholder.com/400x240/111827/ffffff?text=Jeep+Wrangler",
  "Ford Escape": "https://via.placeholder.com/400x240/1f2937/ffffff?text=Ford+Escape",
  "BMW X3": "https://via.placeholder.com/400x240/0e2a47/ffffff?text=BMW+X3",
  "Audi Q5": "https://via.placeholder.com/400x240/162238/ffffff?text=Audi+Q5"
};

const brandImages = {
  Toyota: "https://via.placeholder.com/120x120/0f172a/ffffff?text=Toyota",
  Honda: "https://via.placeholder.com/120x120/1f2937/ffffff?text=Honda",
  Hyundai: "https://via.placeholder.com/120x120/111827/ffffff?text=Hyundai",
  Nissan: "https://via.placeholder.com/120x120/0b1120/ffffff?text=Nissan",
  BMW: "https://via.placeholder.com/120x120/0e2a47/ffffff?text=BMW",
  "Mercedes-Benz": "https://via.placeholder.com/120x120/162238/ffffff?text=Mercedes",
  Jeep: "https://via.placeholder.com/120x120/1f2937/ffffff?text=Jeep",
  Ford: "https://via.placeholder.com/120x120/0f172a/ffffff?text=Ford",
  Audi: "https://via.placeholder.com/120x120/0e2a47/ffffff?text=Audi"
};

const brandContainer = document.getElementById('brandsContainer');
const modelsContainer = document.getElementById('modelsContainer');
const advisorButton = document.getElementById('startAdviceBtn');
const messagesContainer = document.getElementById('messagesContainer');
const chatForm = document.getElementById('chatForm');
const messageInput = document.getElementById('messageInput');
const loadingIndicator = document.getElementById('loadingIndicator');
const recommendationsContainer = document.getElementById('recommendationsContainer');
const clearBtn = document.getElementById('clearBtn');
const suggestionBtns = document.querySelectorAll('.suggestion-btn');
const vehicleModal = document.getElementById('vehicleModal');
const modalClose = document.querySelector('.modal-close');

// Event Listeners
chatForm.addEventListener('submit', (e) => {
  e.preventDefault();
  sendMessage();
});

clearBtn.addEventListener('click', clearConversation);

suggestionBtns.forEach(btn => {
  btn.addEventListener('click', () => {
    messageInput.value = btn.getAttribute('data-suggestion');
    messageInput.focus();
  });
});

modalClose.addEventListener('click', () => {
  vehicleModal.classList.add('hidden');
});

vehicleModal.addEventListener('click', (e) => {
  if (e.target === vehicleModal) {
    vehicleModal.classList.add('hidden');
  }
});

advisorButton.addEventListener('click', () => {
  sendAssistantPrompt('Estoy listo para recibir recomendaciones personalizadas. Ayúdame a elegir el auto ideal según mi presupuesto y familia.');
});

// Funciones principales
async function sendMessage() {
  const message = messageInput.value.trim();
  if (!message || isLoading) return;

  // Agregar mensaje del usuario
  addMessage(message, 'user');
  messageInput.value = '';

  // Mostrar indicador de carga
  isLoading = true;
  loadingIndicator.classList.remove('hidden');

  try {
    // Enviar al backend
    const response = await fetch(`${API_BASE}/chat`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        message: message,
        session_id: SESSION_ID
      })
    });

    const contentType = (response.headers.get('content-type') || '').toLowerCase();
    const responseText = await response.text();

    if (!response.ok) {
      if (contentType.includes('application/json')) {
        const errorData = JSON.parse(responseText);
        addMessage(`Error: ${errorData.error || errorData.message || 'Respuesta inválida'}`, 'assistant');
      } else {
        addMessage(`Error de servidor: respuesta inesperada en HTML o texto:
${responseText.substring(0, 500)}`, 'assistant');
      }
      return;
    }

    if (!contentType.includes('application/json')) {
      addMessage(`Error de conexión: el servidor devolvió una respuesta no JSON. Revisa la ruta /api/chat y asegúrate de que devuelva JSON.`, 'assistant');
      console.error('Respuesta inesperada de /api/chat:', responseText);
      return;
    }

    const data = JSON.parse(responseText);
    addMessage(data.response, 'assistant');

    if (data.recommendations) {
      renderRecommendations(data.recommendations);
    }
  } catch (error) {
    addMessage(`Error de conexión: ${error.message}`, 'assistant');
  } finally {
    isLoading = false;
    loadingIndicator.classList.add('hidden');
  }
}

function addMessage(content, role) {
  const messageGroup = document.createElement('div');
  messageGroup.className = `message-group ${role}`;

  const message = document.createElement('div');
  message.className = 'message';

  const avatar = document.createElement('div');
  avatar.className = 'message-avatar';
  avatar.textContent = role === 'user' ? '👤' : '🤖';

  const contentDiv = document.createElement('div');
  contentDiv.className = 'message-content';

  // Procesar el contenido (puede incluir listas, etc.)
  const lines = content.split('\n');
  lines.forEach(line => {
    if (line.trim()) {
      const p = document.createElement('p');
      p.textContent = line;
      contentDiv.appendChild(p);
    }
  });

  message.appendChild(avatar);
  message.appendChild(contentDiv);
  messageGroup.appendChild(message);
  messagesContainer.appendChild(messageGroup);

  // Scroll al final
  messagesContainer.scrollTop = messagesContainer.scrollHeight;
}

function renderRecommendations(recommendations) {
  recommendationsContainer.innerHTML = '';

  if (!recommendations || recommendations.length === 0) {
    recommendationsContainer.innerHTML = '<p class="empty-state">Proporciona más detalles para obtener recomendaciones</p>';
    return;
  }

  recommendations.slice(0, 5).forEach(rec => {
    const card = document.createElement('div');
    card.className = 'recommendation-card';

    const image = document.createElement('img');
    image.src = getImageForModel(rec.nombre);
    image.alt = rec.nombre;

    const content = document.createElement('div');
    content.className = 'recommendation-card-content';

    const title = document.createElement('h4');
    title.textContent = rec.nombre;

    const description = document.createElement('p');
    description.innerHTML = `
      <strong>Precio:</strong> ${rec.precio} · <strong>Potencia:</strong> ${rec.potencia}
      <br>
      <strong>Consumo:</strong> ${rec.consumo}
    `;

    content.appendChild(title);
    content.appendChild(description);
    card.appendChild(image);
    card.appendChild(content);

    card.addEventListener('click', () => {
      showVehicleDetails(rec);
    });

    recommendationsContainer.appendChild(card);
  });
}

function showVehicleDetails(vehicle) {
  const content = document.getElementById('vehicleDetailsContent');
  content.innerHTML = `
    <div class="vehicle-card-header">
      <img src="${getImageForModel(vehicle.nombre)}" alt="${vehicle.nombre}" />
      <div>
        <h2>${vehicle.nombre}</h2>
        <p>${vehicle.categoria} · ${vehicle.precio}</p>
      </div>
    </div>
    <div class="vehicle-details">
      <div class="detail-group">
        <h3>Especificaciones Técnicas</h3>
        <p><strong>Potencia:</strong> ${vehicle.potencia}</p>
        <p><strong>Consumo:</strong> ${vehicle.consumo}</p>
        <p><strong>Pasajeros:</strong> ${vehicle.pasajeros}</p>
      </div>
      <div class="detail-group">
        <h3>Características</h3>
        <ul>
          ${vehicle.caracteristicas.map(c => `<li>${c}</li>`).join('')}
        </ul>
      </div>
    </div>
  `;
  vehicleModal.classList.remove('hidden');
}

function getImageForModel(modelName) {
  return vehicleImages[modelName] || `https://via.placeholder.com/400x240/0f172a/ffffff?text=${encodeURIComponent(modelName)}`;
}

function getBrandImage(brandName) {
  return brandImages[brandName] || `https://via.placeholder.com/120x120/0f172a/ffffff?text=${encodeURIComponent(brandName)}`;
}

function createBrandCard(brand, vehicles) {
  const card = document.createElement('div');
  card.className = 'brand-card';
  card.addEventListener('click', () => {
    sendAssistantPrompt(`Muéstrame las mejores opciones de la marca ${brand}`);
  });

  const avatar = document.createElement('div');
  avatar.className = 'brand-avatar';
  avatar.style.backgroundImage = `url('${getBrandImage(brand)}')`;
  avatar.style.backgroundSize = 'cover';
  avatar.textContent = brand[0];

  const info = document.createElement('div');
  info.className = 'brand-info';

  const title = document.createElement('h4');
  title.textContent = brand;

  const subtitle = document.createElement('p');
  subtitle.textContent = `${vehicles.length} modelos disponibles`;

  info.appendChild(title);
  info.appendChild(subtitle);
  card.appendChild(avatar);
  card.appendChild(info);

  return card;
}

function createModelCard(vehicle) {
  const card = document.createElement('div');
  card.className = 'model-card';
  card.addEventListener('click', () => {
    sendAssistantPrompt(`Quiero conocer más sobre el ${vehicle.nombre}`);
  });

  const image = document.createElement('img');
  image.src = getImageForModel(vehicle.nombre);
  image.alt = vehicle.nombre;

  const modelText = document.createElement('div');
  modelText.className = 'model-text';

  const title = document.createElement('div');
  title.className = 'model-title';
  title.textContent = vehicle.nombre;

  const subtitle = document.createElement('div');
  subtitle.className = 'model-subtitle';
  subtitle.textContent = `${vehicle.categoria} · ${vehicle.precio}`;

  modelText.appendChild(title);
  modelText.appendChild(subtitle);
  card.appendChild(image);
  card.appendChild(modelText);

  return card;
}

function sendAssistantPrompt(prompt) {
  messageInput.value = prompt;
  sendMessage();
}

async function clearConversation() {
  if (confirm('¿Limpiar la conversación? Esta acción no se puede deshacer.')) {
    try {
      await fetch(`${API_BASE}/clear-session/${SESSION_ID}`, { method: 'POST' });
      location.reload();
    } catch (error) {
      console.error('Error al limpiar conversación:', error);
    }
  }
}

// Inicialización
async function initializeApp() {
  try {
    const response = await fetch(`${API_BASE}/vehicles`);
    if (response.ok) {
      const data = await response.json();
      document.getElementById('totalVehicles').textContent = data.total;

      const brandMap = {};
      data.vehicles.forEach(vehicle => {
        const brand = vehicle.marcas || vehicle.marca || 'General';
        if (!brandMap[brand]) brandMap[brand] = [];
        brandMap[brand].push(vehicle);
      });

      const topBrands = Object.entries(brandMap)
        .sort(([, a], [, b]) => b.length - a.length)
        .slice(0, 6);

      topBrands.forEach(([brand, vehicles]) => {
        brandContainer.appendChild(createBrandCard(brand, vehicles));
      });

      const popularModels = data.vehicles
        .slice(0, 6)
        .map(vehicle => createModelCard(vehicle));

      popularModels.forEach(card => modelsContainer.appendChild(card));
    }
  } catch (error) {
    console.error('Error inicializando app:', error);
  }
}

// Iniciar app
document.addEventListener('DOMContentLoaded', initializeApp);
