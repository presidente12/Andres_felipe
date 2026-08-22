/**
 * ==============================================================================
 * AERONÁUTICA CIVIL DE COLOMBIA - SISTEMA BI & ANALÍTICA DE DATOS
 * MÓDULO DE GESTIÓN Y RENDERIZADO DE GRÁFICOS CHART.JS
 * Estudiante: ANDRES FELIPE TEJEDOR FIGUEROA
 * ==============================================================================
 */

const ChartManager = {
  instances: {},

  // Configuración de colores corporativos
  colors: {
    primary: '#0ea5e9',
    secondary: '#6366f1',
    cyan: '#06b6d4',
    emerald: '#10b981',
    amber: '#f59e0b',
    rose: '#f43f5e',
    purple: '#a855f7',
    grid: 'rgba(255, 255, 255, 0.06)',
    text: '#94a3b8',
    palette: [
      '#0ea5e9', '#6366f1', '#06b6d4', '#10b981', '#f59e0b',
      '#a855f7', '#f43f5e', '#3b82f6', '#14b8a6', '#ec4899'
    ]
  },

  destroy(id) {
    if (this.instances[id]) {
      this.instances[id].destroy();
      delete this.instances[id];
    }
  },

  // 1. Gráfico de Evolución Anual (Línea + Barras)
  renderYearlyTrend(canvasId, data) {
    this.destroy(canvasId);
    const ctx = document.getElementById(canvasId);
    if (!ctx) return;

    const labels = data.map(d => d.ano);
    const pax = data.map(d => d.pasajeros);
    const vuelos = data.map(d => d.vuelos);

    this.instances[canvasId] = new Chart(ctx, {
      type: 'line',
      data: {
        labels: labels,
        datasets: [
          {
            label: 'Pasajeros Comerciales',
            data: pax,
            borderColor: this.colors.primary,
            backgroundColor: 'rgba(14, 165, 233, 0.15)',
            borderWidth: 3,
            fill: true,
            tension: 0.35,
            yAxisID: 'y'
          },
          {
            label: 'Operaciones de Vuelo',
            data: vuelos,
            type: 'bar',
            backgroundColor: 'rgba(99, 102, 241, 0.4)',
            borderColor: this.colors.secondary,
            borderWidth: 1,
            borderRadius: 6,
            yAxisID: 'y1'
          }
        ]
      },
      options: {
        responsive: true,
        maintainAspectRatio: false,
        interaction: { mode: 'index', intersect: false },
        plugins: {
          legend: { labels: { color: this.colors.text, font: { family: 'Inter', size: 12 } } },
          tooltip: {
            callbacks: {
              label: (ctx) => `${ctx.dataset.label}: ${ctx.raw.toLocaleString()} ${ctx.datasetIndex === 0 ? 'Pax' : 'Vuelos'}`
            }
          }
        },
        scales: {
          x: { grid: { color: this.colors.grid }, ticks: { color: this.colors.text } },
          y: {
            type: 'linear',
            display: true,
            position: 'left',
            grid: { color: this.colors.grid },
            ticks: { color: this.colors.text, callback: (v) => (v / 1e6).toFixed(1) + 'M' }
          },
          y1: {
            type: 'linear',
            display: true,
            position: 'right',
            grid: { drawOnChartArea: false },
            ticks: { color: this.colors.text, callback: (v) => (v / 1e3).toFixed(0) + 'K' }
          }
        }
      }
    });
  },

  // 2. Gráfico de Evolución Mensual Continua
  renderMonthlyTrend(canvasId, data) {
    this.destroy(canvasId);
    const ctx = document.getElementById(canvasId);
    if (!ctx) return;

    const labels = data.map(d => d.periodo);
    const pax = data.map(d => d.pasajeros);

    this.instances[canvasId] = new Chart(ctx, {
      type: 'line',
      data: {
        labels: labels,
        datasets: [{
          label: 'Pasajeros Mensuales',
          data: pax,
          borderColor: this.colors.cyan,
          backgroundColor: 'rgba(6, 182, 212, 0.12)',
          borderWidth: 2,
          fill: true,
          tension: 0.3,
          pointRadius: 1.5
        }]
      },
      options: {
        responsive: true,
        maintainAspectRatio: false,
        plugins: {
          legend: { display: false },
          tooltip: {
            callbacks: {
              label: (ctx) => `Pasajeros: ${ctx.raw.toLocaleString()} Pax`
            }
          }
        },
        scales: {
          x: { grid: { color: this.colors.grid }, ticks: { color: this.colors.text, maxTicksLimit: 14 } },
          y: { grid: { color: this.colors.grid }, ticks: { color: this.colors.text, callback: (v) => (v / 1e3).toLocaleString() + 'K' } }
        }
      }
    });
  },

  // 3. Gráfico de Barras Horizontales (Top Aerolíneas / Ciudades)
  renderHorizontalBar(canvasId, labels, values, labelTitle = 'Pasajeros', color = '#0ea5e9') {
    this.destroy(canvasId);
    const ctx = document.getElementById(canvasId);
    if (!ctx) return;

    this.instances[canvasId] = new Chart(ctx, {
      type: 'bar',
      data: {
        labels: labels,
        datasets: [{
          label: labelTitle,
          data: values,
          backgroundColor: color,
          borderRadius: 6
        }]
      },
      options: {
        indexAxis: 'y',
        responsive: true,
        maintainAspectRatio: false,
        plugins: {
          legend: { display: false },
          tooltip: {
            callbacks: {
              label: (ctx) => `${labelTitle}: ${ctx.raw.toLocaleString()}`
            }
          }
        },
        scales: {
          x: { grid: { color: this.colors.grid }, ticks: { color: this.colors.text, callback: (v) => (v / 1e6).toFixed(1) + 'M' } },
          y: { grid: { display: false }, ticks: { color: '#ffffff', font: { size: 11, weight: '500' } } }
        }
      }
    });
  },

  // 4. Gráfico Donut (Distribución de Tráfico / Tipo de Vuelo)
  renderDonut(canvasId, labels, values, title = '') {
    this.destroy(canvasId);
    const ctx = document.getElementById(canvasId);
    if (!ctx) return;

    this.instances[canvasId] = new Chart(ctx, {
      type: 'doughnut',
      data: {
        labels: labels,
        datasets: [{
          data: values,
          backgroundColor: this.colors.palette.slice(0, labels.length),
          borderColor: '#111827',
          borderWidth: 2
        }]
      },
      options: {
        responsive: true,
        maintainAspectRatio: false,
        cutout: '68%',
        plugins: {
          legend: { position: 'bottom', labels: { color: this.colors.text, font: { family: 'Inter', size: 11 } } },
          tooltip: {
            callbacks: {
              label: (ctx) => {
                const total = ctx.dataset.data.reduce((a, b) => a + b, 0);
                const pct = total > 0 ? ((ctx.raw / total) * 100).toFixed(1) : 0;
                return `${ctx.label}: ${ctx.raw.toLocaleString()} (${pct}%)`;
              }
            }
          }
        }
      }
    });
  }
};
