/**
 * ==============================================================================
 * AERONÁUTICA CIVIL DE COLOMBIA - SISTEMA BI & ANALÍTICA DE DATOS
 * MÓDULO DE ANÁLISIS EXPLORATORIO (EDA), PREGUNTAS DE NEGOCIO Y STORYBOARD
 * Estudiante: ANDRES FELIPE TEJEDOR FIGUEROA
 * ==============================================================================
 */

const EDAModule = {
  async init() {
    await Promise.all([
      this.loadQuestions(),
      this.loadStoryboard(),
      this.loadKPIDefinitions()
    ]);
  },

  async loadQuestions() {
    try {
      const res = await fetch('/api/eda');
      const data = await res.json();
      const container = document.getElementById('eda-questions-container');
      if (!container || !data.preguntas) return;

      container.innerHTML = data.preguntas.map(q => `
        <div class="card" style="margin-bottom: 1.5rem; border-left: 4px solid var(--accent-blue);">
          <div class="card-header" style="margin-bottom: 0.85rem;">
            <div>
              <span class="badge badge-info" style="margin-bottom: 0.35rem;">${q.id}</span>
              <h3 style="font-size: 1.1rem; color: #fff;">${q.pregunta}</h3>
            </div>
          </div>
          <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); gap: 1rem; margin-bottom: 1rem;">
            <div style="background: rgba(0,0,0,0.25); padding: 0.85rem; border-radius: var(--radius-sm);">
              <span style="font-size: 0.72rem; text-transform: uppercase; color: var(--accent-cyan); font-weight: 700;">Variables Involucradas:</span>
              <p style="font-size: 0.82rem; color: #fff; margin-top: 0.2rem;">${q.variables.join(', ')}</p>
            </div>
            <div style="background: rgba(0,0,0,0.25); padding: 0.85rem; border-radius: var(--radius-sm);">
              <span style="font-size: 0.72rem; text-transform: uppercase; color: var(--accent-purple); font-weight: 700;">Visualización Recomendada:</span>
              <p style="font-size: 0.82rem; color: #fff; margin-top: 0.2rem;">${q.visualizacion}</p>
            </div>
          </div>
          <div style="margin-bottom: 0.85rem;">
            <strong style="font-size: 0.85rem; color: var(--accent-emerald);">Resultado Basado en Datos Reales:</strong>
            <p style="font-size: 0.85rem; color: var(--text-secondary); margin-top: 0.25rem; line-height: 1.6;">${q.resultado_real}</p>
          </div>
          <div style="margin-bottom: 0.85rem;">
            <strong style="font-size: 0.85rem; color: var(--accent-amber);">Principal Hallazgo Empírico:</strong>
            <p style="font-size: 0.85rem; color: var(--text-secondary); margin-top: 0.25rem;">${q.hallazgos}</p>
          </div>
          <div style="background: rgba(14, 165, 233, 0.08); padding: 0.85rem; border-radius: var(--radius-sm); border: 1px solid rgba(14, 165, 233, 0.2);">
            <strong style="font-size: 0.82rem; color: var(--accent-cyan);">Utilidad para la Toma de Decisiones:</strong>
            <p style="font-size: 0.82rem; color: var(--text-primary); margin-top: 0.2rem;">${q.utilidad_decisiones}</p>
          </div>
        </div>
      `).join('');
    } catch (err) {
      console.error('Error cargando preguntas EDA:', err);
    }
  },

  async loadStoryboard() {
    try {
      const res = await fetch('/api/storyboard');
      const data = await res.json();
      const container = document.getElementById('storyboard-container');
      if (!container || !data.niveles) return;

      container.innerHTML = data.niveles.map(sb => `
        <div class="storyboard-card">
          <div style="display: flex; align-items: center; justify-content: space-between; margin-bottom: 0.75rem;">
            <span class="storyboard-badge">${sb.nivel}</span>
            <span style="font-size: 0.75rem; color: var(--text-muted);">Arquitectura BI</span>
          </div>
          <h3 style="font-size: 1.15rem; color: #fff; margin-bottom: 0.5rem;">${sb.titulo}</h3>
          <p style="font-size: 0.85rem; color: var(--accent-cyan); margin-bottom: 0.85rem;"><strong>Objetivo:</strong> ${sb.objetivo}</p>
          <div style="background: rgba(0,0,0,0.3); padding: 0.85rem; border-radius: var(--radius-sm); margin-bottom: 0.85rem;">
            <span style="font-size: 0.75rem; font-weight: 700; color: var(--text-secondary); text-transform: uppercase;">Componentes y Gráficos:</span>
            <ul style="padding-left: 1.25rem; font-size: 0.82rem; color: var(--text-secondary); margin-top: 0.35rem;">
              ${sb.componentes.map(c => `<li>${c}</li>`).join('')}
            </ul>
          </div>
          <div style="font-size: 0.82rem; color: var(--accent-emerald);">
            <strong>Decisión Estratégica Apoyada:</strong> ${sb.decision_apoyada}
          </div>
        </div>
      `).join('');
    } catch (err) {
      console.error('Error cargando storyboard:', err);
    }
  },

  async loadKPIDefinitions() {
    try {
      const res = await fetch('/api/kpi_definitions');
      const data = await res.json();
      const container = document.getElementById('kpis-methodology-container');
      if (!container || !data.kpis) return;

      container.innerHTML = data.kpis.map(k => `
        <div class="card" style="border-top: 3px solid var(--accent-blue);">
          <div style="display: flex; justify-content: space-between; align-items: flex-start; margin-bottom: 0.75rem;">
            <div>
              <span class="badge badge-info">${k.codigo}</span>
              <h3 style="font-size: 1.05rem; color: #fff; margin-top: 0.35rem;">${k.nombre}</h3>
            </div>
            <span style="font-size: 0.72rem; color: var(--accent-cyan); background: rgba(6,182,212,0.1); padding: 0.2rem 0.5rem; border-radius: 4px;">${k.periodicidad}</span>
          </div>
          <p style="font-size: 0.82rem; color: var(--text-secondary); margin-bottom: 0.85rem;">${k.objetivo}</p>
          <div style="background: rgba(0,0,0,0.3); padding: 0.75rem; border-radius: var(--radius-sm); margin-bottom: 0.85rem; font-family: 'JetBrains Mono', monospace; font-size: 0.8rem; color: var(--accent-cyan);">
            Fórmula: ${k.formula}
          </div>
          <div style="display: flex; justify-content: space-between; font-size: 0.82rem; margin-bottom: 0.75rem;">
            <span style="color: var(--text-muted);">Unidad: <strong style="color: #fff;">${k.unidad}</strong></span>
            <span style="color: var(--accent-emerald); font-weight: 700;">${k.valor_global}</span>
          </div>
          <div style="font-size: 0.78rem; color: var(--text-secondary); border-top: 1px solid var(--border-color); padding-top: 0.75rem;">
            <strong>Utilidad en Decisiones:</strong> ${k.utilidad_decisiones}
          </div>
        </div>
      `).join('');
    } catch (err) {
      console.error('Error cargando definiciones de KPIs:', err);
    }
  }
};
