const BUDGET_RANGES = {
  bajo: [0, 25000],
  medio: [25000, 50000],
  alto: [50000, 100000],
  muy_alto: [100000, Infinity],
};

const CONSUMO_PRIORIDAD = {
  muy_bajo: 5,
  bajo: 4,
  medio: 3,
  "medio-alto": 2,
  alto: 1,
};

const VEHICLES_DATABASE = {
  sedanes: {
    "Toyota Corolla": {
      precio: "20-25k",
      consumo: "bajo",
      tamaño: "compacto",
      pasajeros: 5,
      maletero: "pequeño",
      traccion: "delantera",
      potencia: "140hp",
      tipo_combustible: "gasolina",
      transmision: "manual/automatica",
      marcas: "Toyota",
      caracteristicas: ["confiable", "economico", "bajo mantenimiento"],
      ciudad: true,
      familia: true,
    },
    "Honda Civic": {
      precio: "22-27k",
      consumo: "bajo",
      tamaño: "compacto",
      pasajeros: 5,
      maletero: "pequeño",
      traccion: "delantera",
      potencia: "158hp",
      tipo_combustible: "gasolina",
      transmision: "manual/automatica",
      marcas: "Honda",
      caracteristicas: ["deportivo", "economico", "buena maniobrabilidad"],
      ciudad: true,
      familia: true,
    },
    "Hyundai Elantra": {
      precio: "18-23k",
      consumo: "bajo",
      tamaño: "compacto",
      pasajeros: 5,
      maletero: "pequeño",
      traccion: "delantera",
      potencia: "147hp",
      tipo_combustible: "gasolina",
      transmision: "manual/automatica",
      marcas: "Hyundai",
      caracteristicas: ["economico", "buena garantia", "tecnologia moderna"],
      ciudad: true,
      familia: true,
    },
    "Nissan Altima": {
      precio: "25-32k",
      consumo: "bajo",
      tamaño: "mediano",
      pasajeros: 5,
      maletero: "mediano",
      traccion: "delantera",
      potencia: "182hp",
      tipo_combustible: "gasolina",
      transmision: "automatica",
      marcas: "Nissan",
      caracteristicas: ["comodo", "espacioso", "confiable"],
      ciudad: false,
      familia: true,
    },
    "BMW 3 Series": {
      precio: "45-60k",
      consumo: "medio",
      tamaño: "mediano",
      pasajeros: 5,
      maletero: "mediano",
      traccion: "delantera/total",
      potencia: "255hp",
      tipo_combustible: "gasolina/diesel",
      transmision: "automatica",
      marcas: "BMW",
      caracteristicas: ["lujo", "desempeño", "tecnologia avanzada"],
      ciudad: false,
      familia: true,
      lujo: true,
    },
    "Mercedes-Benz C-Class": {
      precio: "50-65k",
      consumo: "medio",
      tamaño: "mediano",
      pasajeros: 5,
      maletero: "mediano",
      traccion: "delantera/total",
      potencia: "255hp",
      tipo_combustible: "gasolina/diesel",
      transmision: "automatica",
      marcas: "Mercedes-Benz",
      caracteristicas: ["lujo", "elegante", "confiable"],
      ciudad: false,
      familia: true,
      lujo: true,
    },
  },
  suv: {
    "Toyota RAV4": {
      precio: "28-35k",
      consumo: "medio",
      tamaño: "compacto",
      pasajeros: 5,
      maletero: "grande",
      traccion: "total",
      potencia: "203hp",
      tipo_combustible: "gasolina/hibrido",
      transmision: "automatica",
      marcas: "Toyota",
      caracteristicas: ["confiable", "versátil", "tracción integral"],
      ciudad: false,
      familia: true,
      aventura: true,
    },
    "Honda CR-V": {
      precio: "30-37k",
      consumo: "medio",
      tamaño: "compacto",
      pasajeros: 5,
      maletero: "grande",
      traccion: "total",
      potencia: "190hp",
      tipo_combustible: "gasolina/hibrido",
      transmision: "automatica",
      marcas: "Honda",
      caracteristicas: ["espacioso", "confiable", "buena maniobrabilidad"],
      ciudad: true,
      familia: true,
      aventura: true,
    },
    "Hyundai Tucson": {
      precio: "25-32k",
      consumo: "medio",
      tamaño: "compacto",
      pasajeros: 5,
      maletero: "grande",
      traccion: "total",
      potencia: "182hp",
      tipo_combustible: "gasolina",
      transmision: "automatica",
      marcas: "Hyundai",
      caracteristicas: ["economico", "moderno", "buena tecnologia"],
      ciudad: true,
      familia: true,
      aventura: true,
    },
    "Jeep Wrangler": {
      precio: "35-50k",
      consumo: "alto",
      tamaño: "mediano",
      pasajeros: 5,
      maletero: "mediano",
      traccion: "total",
      potencia: "285hp",
      tipo_combustible: "gasolina",
      transmision: "manual/automatica",
      marcas: "Jeep",
      caracteristicas: ["todoterreno", "aventura", "durable"],
      ciudad: false,
      aventura: true,
      offroad: true,
    },
    "Ford Escape": {
      precio: "28-35k",
      consumo: "medio",
      tamaño: "compacto",
      pasajeros: 5,
      maletero: "grande",
      traccion: "total",
      potencia: "250hp",
      tipo_combustible: "gasolina",
      transmision: "automatica",
      marcas: "Ford",
      caracteristicas: ["deportivo", "confiable", "tracción integral"],
      ciudad: true,
      familia: true,
      aventura: true,
    },
    "BMW X3": {
      precio: "50-70k",
      consumo: "medio",
      tamaño: "mediano",
      pasajeros: 5,
      maletero: "grande",
      traccion: "total",
      potencia: "255hp",
      tipo_combustible: "gasolina/diesel",
      transmision: "automatica",
      marcas: "BMW",
      caracteristicas: ["lujo", "desempeño", "tecnologia avanzada"],
      ciudad: false,
      familia: true,
      aventura: true,
      lujo: true,
    },
    "Audi Q5": {
      precio: "55-75k",
      consumo: "medio",
      tamaño: "mediano",
      pasajeros: 5,
      maletero: "grande",
      traccion: "total",
      potencia: "261hp",
      tipo_combustible: "gasolina",
      transmision: "automatica",
      marcas: "Audi",
      caracteristicas: ["lujo", "elegante", "tecnologia premium"],
      ciudad: false,
      familia: true,
      aventura: true,
      lujo: true,
    },
  },
  camiones: {
    "Ford F-150": {
      precio: "35-55k",
      consumo: "alto",
      tamaño: "grande",
      pasajeros: 5,
      maletero: "muy_grande",
      traccion: "total",
      potencia: "510hp",
      tipo_combustible: "gasolina",
      transmision: "automatica",
      marcas: "Ford",
      caracteristicas: ["potente", "versatil", "confiable"],
      ciudad: false,
      trabajo: true,
      aventura: true,
    },
    "Chevrolet Silverado": {
      precio: "32-52k",
      consumo: "alto",
      tamaño: "grande",
      pasajeros: 5,
      maletero: "muy_grande",
      traccion: "total",
      potencia: "420hp",
      tipo_combustible: "gasolina",
      transmision: "automatica",
      marcas: "Chevrolet",
      caracteristicas: ["potente", "capacidad de carga", "confiable"],
      ciudad: false,
      trabajo: true,
      aventura: true,
    },
    "Toyota Tacoma": {
      precio: "30-45k",
      consumo: "medio-alto",
      tamaño: "mediano",
      pasajeros: 5,
      maletero: "grande",
      traccion: "total",
      potencia: "278hp",
      tipo_combustible: "gasolina",
      transmision: "manual/automatica",
      marcas: "Toyota",
      caracteristicas: ["confiable", "durable", "buena tracción"],
      ciudad: false,
      trabajo: true,
      aventura: true,
    },
    "Dodge Ram": {
      precio: "32-50k",
      consumo: "alto",
      tamaño: "grande",
      pasajeros: 5,
      maletero: "muy_grande",
      traccion: "total",
      potencia: "395hp",
      tipo_combustible: "gasolina",
      transmision: "automatica",
      marcas: "Dodge",
      caracteristicas: ["potente", "resistente", "capacidad de carga"],
      ciudad: false,
      trabajo: true,
      aventura: true,
    },
  },
  hatchbacks: {
    "Volkswagen Golf": {
      precio: "20-28k",
      consumo: "bajo",
      tamaño: "compacto",
      pasajeros: 5,
      maletero: "pequeño",
      traccion: "delantera",
      potencia: "147hp",
      tipo_combustible: "gasolina",
      transmision: "manual/automatica",
      marcas: "Volkswagen",
      caracteristicas: ["practico", "eficiente", "confortable"],
      ciudad: true,
      familia: true,
    },
    "Mazda 3": {
      precio: "21-28k",
      consumo: "bajo",
      tamaño: "compacto",
      pasajeros: 5,
      maletero: "pequeño",
      traccion: "delantera",
      potencia: "155hp",
      tipo_combustible: "gasolina",
      transmision: "manual/automatica",
      marcas: "Mazda",
      caracteristicas: ["diseño moderno", "manejo deportivo", "eficiente"],
      ciudad: true,
      familia: true,
    },
    "Ford Focus": {
      precio: "19-25k",
      consumo: "bajo",
      tamaño: "compacto",
      pasajeros: 5,
      maletero: "pequeño",
      traccion: "delantera",
      potencia: "160hp",
      tipo_combustible: "gasolina",
      transmision: "manual/automatica",
      marcas: "Ford",
      caracteristicas: ["económico", "fácil de conducir", "confiable"],
      ciudad: true,
      familia: true,
    },
    "Hyundai i30": {
      precio: "18-24k",
      consumo: "bajo",
      tamaño: "compacto",
      pasajeros: 5,
      maletero: "pequeño",
      traccion: "delantera",
      potencia: "147hp",
      tipo_combustible: "gasolina",
      transmision: "manual/automatica",
      marcas: "Hyundai",
      caracteristicas: ["confiable", "espacioso", "buena tecnología"],
      ciudad: true,
      familia: true,
    },
  },
  deportivos: {
    "Chevrolet Corvette": {
      precio: "60-80k",
      consumo: "alto",
      tamaño: "mediano",
      pasajeros: 4,
      maletero: "pequeño",
      traccion: "trasera",
      potencia: "495hp",
      tipo_combustible: "gasolina",
      transmision: "automatica/manual",
      marcas: "Chevrolet",
      caracteristicas: ["rendimiento", "lujo", "deportivo"],
      deportivo: true,
      lujo: true,
    },
    "Dodge Charger": {
      precio: "35-45k",
      consumo: "alto",
      tamaño: "mediano",
      pasajeros: 5,
      maletero: "mediano",
      traccion: "trasera",
      potencia: "300hp",
      tipo_combustible: "gasolina",
      transmision: "automatica",
      marcas: "Dodge",
      caracteristicas: ["potente", "muscular", "deportivo"],
      deportivo: true,
    },
    "Ford Mustang": {
      precio: "30-45k",
      consumo: "alto",
      tamaño: "mediano",
      pasajeros: 4,
      maletero: "pequeño",
      traccion: "trasera",
      potencia: "310hp",
      tipo_combustible: "gasolina",
      transmision: "automatica/manual",
      marcas: "Ford",
      caracteristicas: ["potente", "clásico", "performance"],
      deportivo: true,
    },
    "BMW M440i": {
      precio: "55-65k",
      consumo: "medio",
      tamaño: "mediano",
      pasajeros: 4,
      maletero: "mediano",
      traccion: "trasera/total",
      potencia: "382hp",
      tipo_combustible: "gasolina",
      transmision: "automatica",
      marcas: "BMW",
      caracteristicas: ["lujo", "deportivo", "tecnologia premium"],
      deportivo: true,
      lujo: true,
    },
    "Porsche 911": {
      precio: "90-120k",
      consumo: "alto",
      tamaño: "mediano",
      pasajeros: 4,
      maletero: "pequeño",
      traccion: "trasera/total",
      potencia: "379hp",
      tipo_combustible: "gasolina",
      transmision: "automatica/manual",
      marcas: "Porsche",
      caracteristicas: ["lujo", "performance", "exclusividad"],
      deportivo: true,
      lujo: true,
    },
  },
  electricos: {
    "Tesla Model 3": {
      precio: "40-55k",
      consumo: "muy_bajo",
      tamaño: "mediano",
      pasajeros: 5,
      maletero: "mediano",
      traccion: "total",
      potencia: "283hp",
      tipo_combustible: "electrico",
      transmision: "automatica",
      marcas: "Tesla",
      caracteristicas: ["tecnologia avanzada", "ecologico", "innovador"],
      ciudad: true,
      ecologico: true,
      tecnologia: true,
    },
    "Tesla Model Y": {
      precio: "55-70k",
      consumo: "muy_bajo",
      tamaño: "mediano",
      pasajeros: 5,
      maletero: "grande",
      traccion: "total",
      potencia: "384hp",
      tipo_combustible: "electrico",
      transmision: "automatica",
      marcas: "Tesla",
      caracteristicas: ["ecologico", "espacioso", "tecnologia avanzada"],
      familia: true,
      ecologico: true,
      tecnologia: true,
    },
    "Nissan Leaf": {
      precio: "28-35k",
      consumo: "muy_bajo",
      tamaño: "compacto",
      pasajeros: 5,
      maletero: "mediano",
      traccion: "delantera",
      potencia: "147hp",
      tipo_combustible: "electrico",
      transmision: "automatica",
      marcas: "Nissan",
      caracteristicas: ["ecologico", "accesible", "eficiente"],
      ciudad: true,
      ecologico: true,
    },
    "Chevrolet Bolt": {
      precio: "30-38k",
      consumo: "muy_bajo",
      tamaño: "compacto",
      pasajeros: 5,
      maletero: "mediano",
      traccion: "delantera",
      potencia: "200hp",
      tipo_combustible: "electrico",
      transmision: "automatica",
      marcas: "Chevrolet",
      caracteristicas: ["ecologico", "compacto", "tecnologia moderna"],
      ciudad: true,
      ecologico: true,
    },
    "Audi e-tron": {
      precio: "70-90k",
      consumo: "muy_bajo",
      tamaño: "mediano",
      pasajeros: 5,
      maletero: "grande",
      traccion: "total",
      potencia: "355hp",
      tipo_combustible: "electrico",
      transmision: "automatica",
      marcas: "Audi",
      caracteristicas: ["lujo", "ecologico", "tecnologia premium"],
      ecologico: true,
      lujo: true,
      tecnologia: true,
    },
  },
  hibridos: {
    "Toyota Prius": {
      precio: "25-35k",
      consumo: "muy_bajo",
      tamaño: "mediano",
      pasajeros: 5,
      maletero: "mediano",
      traccion: "delantera",
      potencia: "121hp",
      tipo_combustible: "hibrido",
      transmision: "automatica",
      marcas: "Toyota",
      caracteristicas: ["ecologico", "eficiente", "confiable"],
      familia: true,
      ecologico: true,
    },
    "Honda Accord Hibrido": {
      precio: "32-40k",
      consumo: "bajo",
      tamaño: "mediano",
      pasajeros: 5,
      maletero: "mediano",
      traccion: "delantera",
      potencia: "212hp",
      tipo_combustible: "hibrido",
      transmision: "automatica",
      marcas: "Honda",
      caracteristicas: ["eficiente", "potente", "confortable"],
      ciudad: false,
      familia: true,
      tecnologia: true,
      ecologico: true,
    },
    "Lexus RX Hibrido": {
      precio: "50-65k",
      consumo: "bajo",
      tamaño: "mediano",
      pasajeros: 5,
      maletero: "grande",
      traccion: "total",
      potencia: "308hp",
      tipo_combustible: "hibrido",
      transmision: "automatica",
      marcas: "Lexus",
      caracteristicas: ["lujo", "eficiente", "confortable"],
      ciudad: false,
      familia: true,
      tecnologia: true,
      ecologico: true,
      lujo: true,
    },
  },
};

function parsePriceValue(priceText) {
  const raw = priceText.toLowerCase().replace(/\$/g, "").replace(/k/g, "").trim();
  const parts = raw.split("-");
  const first = parts[0].replace("más de", "").trim();
  return Number(first) * 1000;
}

function calculateMatchScore(vehicle, preferences) {
  let score = 0;
  let maxScore = 0;

  // Presupuesto - 30%
  if (preferences.presupuesto) {
    maxScore += 30;
    const [min, max] = BUDGET_RANGES[preferences.presupuesto];
    const priceValue = parsePriceValue(vehicle.precio);
    if (priceValue >= min && priceValue <= max) {
      score += 30;
    } else if (priceValue > max) {
      score += Math.max(0, 30 - (priceValue - max) / 1000);
    } else {
      score += Math.max(0, 30 - (min - priceValue) / 1000);
    }
  }

  // Tipo de uso - 25%
  if (preferences.tipo_uso) {
    maxScore += 25;
    if (vehicle[preferences.tipo_uso]) {
      score += 25;
    } else {
      const affinity = {
        ciudad: vehicle.ciudad,
        familia: vehicle.familia,
        aventura: vehicle.aventura,
        trabajo: vehicle.trabajo,
        deportivo: vehicle.deportivo,
        ecologico: vehicle.ecologico,
      };
      if (affinity[preferences.tipo_uso]) {
        score += 15;
      }
    }
  }

  // Consumo - 15%
  if (preferences.consumo_importante) {
    maxScore += 15;
    const vehiclePriority = CONSUMO_PRIORIDAD[vehicle.consumo] || 0;
    const preferencePriority = CONSUMO_PRIORIDAD[preferences.consumo_importante] || 0;
    if (vehiclePriority >= preferencePriority) {
      score += 15;
    } else if (preferencePriority > 0) {
      score += Math.max(0, 15 * (vehiclePriority / preferencePriority));
    }
  }

  // Tracción - 10%
  if (preferences.traccion) {
    maxScore += 10;
    if (vehicle.traccion && vehicle.traccion.includes(preferences.traccion)) {
      score += 10;
    }
  }

  // Pasajeros - 5%
  if (preferences.pasajeros) {
    maxScore += 5;
    if (vehicle.pasajeros >= preferences.pasajeros) {
      score += 5;
    }
  }

  // Combustible - 5%
  if (preferences.combustible) {
    maxScore += 5;
    if (vehicle.tipo_combustible.toLowerCase().includes(preferences.combustible)) {
      score += 5;
    }
  }

  // Lujo - 5%
  if (preferences.lujo) {
    maxScore += 5;
    if (vehicle.lujo) {
      score += 5;
    }
  }

  // Tecnología - 5%
  if (preferences.tecnologia) {
    maxScore += 5;
    if (vehicle.tecnologia) {
      score += 5;
    }
  }

  return maxScore > 0 ? (score / maxScore) * 100 : 0;
}

function getRecommendations(preferences, topN = 5) {
  const recommendations = [];

  Object.entries(VEHICLES_DATABASE).forEach(([categoria, vehicles]) => {
    Object.entries(vehicles).forEach(([nombre, datos]) => {
      const score = calculateMatchScore(datos, preferences);
      if (score > 0) {
        recommendations.push({ nombre, categoria, score, datos });
      }
    });
  });

  return recommendations.sort((a, b) => b.score - a.score).slice(0, topN);
}

function renderRecommendations(recommendations) {
  const resultsContent = document.getElementById("resultsContent");
  const resultsSection = document.getElementById("results");

  resultsContent.innerHTML = "";
  resultsSection.classList.remove("hidden");

  if (!recommendations.length) {
    resultsContent.innerHTML = `<p>No se encontraron recomendaciones con los criterios especificados.</p>`;
    return;
  }

  recommendations.forEach((rec, index) => {
    const card = document.createElement("div");
    card.className = "result-card";

    const features = rec.datos.caracteristicas.join(", ");

    card.innerHTML = `
      <h3>${index + 1}. ${rec.nombre}</h3>
      <p><strong>Categoria:</strong> ${rec.categoria.toUpperCase()}</p>
      <p><strong>Compatibilidad:</strong> ${rec.score.toFixed(1)}%</p>
      <ul class="result-list">
        <li><strong>Precio:</strong> ${rec.datos.precio}</li>
        <li><strong>Potencia:</strong> ${rec.datos.potencia}</li>
        <li><strong>Consumo:</strong> ${rec.datos.consumo}</li>
        <li><strong>Pasajeros:</strong> ${rec.datos.pasajeros}</li>
        <li><strong>Características:</strong> ${features}</li>
      </ul>
    `;

    resultsContent.appendChild(card);
  });
}

function buildPreferences() {
  const presupuesto = document.getElementById("presupuesto").value;
  const tipoUso = document.getElementById("tipoUso").value;
  const tamano = document.getElementById("tamano").value;
  const eficiencia = document.getElementById("eficiencia").value;
  const caracteristicas = document.getElementById("caracteristicas").value;

  const prefs = {
    presupuesto,
    tipo_uso: tipoUso,
    tamano,
    consumo_importante: null,
    traccion: null,
    pasajeros: null,
    combustible: null,
    lujo: false,
    tecnologia: false,
  };

  if (eficiencia === "3") prefs.consumo_importante = "bajo";
  if (eficiencia === "4") prefs.consumo_importante = "muy_bajo";

  if (caracteristicas === "lujo" || caracteristicas === "ambas") prefs.lujo = true;
  if (caracteristicas === "tecnologia" || caracteristicas === "ambas") prefs.tecnologia = true;

  return prefs;
}

document.addEventListener("DOMContentLoaded", () => {
  const preferencesForm = document.getElementById("preferencesForm");

  preferencesForm.addEventListener("submit", (event) => {
    event.preventDefault();
    const preferences = buildPreferences();
    const recommendations = getRecommendations(preferences, 6);
    renderRecommendations(recommendations);
  });
});
