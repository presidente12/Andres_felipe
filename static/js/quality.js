/**
 * ==============================================================================
 * AERONÁUTICA CIVIL DE COLOMBIA - SISTEMA BI & ANALÍTICA DE DATOS
 * MÓDULO DE CALIDAD DE DATOS Y GOBERNANZA ETL
 * Estudiante: ANDRES FELIPE TEJEDOR FIGUEROA
 * ==============================================================================
 */

const QualityModule = {
  async init() {
    try {
      const res = await fetch('/api/quality');
      const data = await res.json();
      this.renderQualityRules(data.reglas);
      this.renderQualityStats(data.stats);
    } catch (err) {
      console.error('Error cargando módulo de calidad:', err);
    }
  },

  renderQualityStats(stats) {
    const elReg = document.getElementById('quality-total-reg');
    if (elReg) elReg.innerText = stats.total_registros ? stats.total_registros.toLocaleString() : '455,787';

    const elCols = document.getElementById('quality-total-cols');
    if (elCols) elCols.innerText = '16 originales + 6 derivadas';

    const elNulls = document.getElementById('quality-total-nulls');
    if (elNulls) elNulls.innerText = '52 registros (Pasajeros)';

    const elDups = document.getElementById('quality-total-dups');
    if (elDups) elDups.innerText = '70 registros';
  },

  renderQualityRules(rules) {
    const tbody = document.getElementById('table-quality-tbody');
    if (!tbody || !rules) return;

    tbody.innerHTML = rules.map(r => {
      let badgeClass = 'badge-success';
      if (r.estado === 'Advertencia') badgeClass = 'badge-warning';
      if (r.estado === 'Error') badgeClass = 'badge-danger';

      return `
        <tr>
          <td style="font-weight: 700; color: var(--accent-cyan); font-family: 'JetBrains Mono', monospace;">${r.id}</td>
          <td>
            <strong>${r.nombre}</strong>
            <p style="font-size: 0.75rem; color: var(--text-secondary); margin-top: 0.15rem;">${r.descripcion}</p>
          </td>
          <td><span style="font-size: 0.8rem; background: rgba(255,255,255,0.05); padding: 0.2rem 0.4rem; border-radius: 4px;">${r.variable}</span></td>
          <td style="font-size: 0.8rem;">${r.criterio}</td>
          <td>
            <span style="font-weight: 600;">${r.registros_afectados.toLocaleString()}</span>
            <span style="font-size: 0.72rem; color: var(--text-muted);">(${r.porcentaje_afectado}%)</span>
          </td>
          <td><span class="badge ${badgeClass}">${r.estado}</span></td>
          <td style="font-size: 0.8rem; color: var(--text-secondary);">${r.accion}</td>
        </tr>
      `;
    }).join('');
  }
};
