/**
 * ==============================================================================
 * AERONÁUTICA CIVIL DE COLOMBIA - SISTEMA BI & ANALÍTICA DE DATOS
 * MÓDULO DEL INFORME TÉCNICO OFICIAL INTEGRADO
 * Estudiante: ANDRES FELIPE TEJEDOR FIGUEROA
 * Docente: MG. ANDREW ARNEDO PERTUZ
 * ==============================================================================
 */

const ReportModule = {
  async init() {
    try {
      const res = await fetch('/api/report');
      const data = await res.json();
      this.renderReport(data);
    } catch (err) {
      console.error('Error cargando informe técnico:', err);
    }
  },

  renderReport(data) {
    const container = document.getElementById('report-paper-container');
    if (!container || !data) return;

    const p = data.portada;
    const p1 = data.parte_1;
    const p2 = data.parte_2;
    const p3 = data.parte_3;
    const p4 = data.parte_4;
    const conc = data.conclusiones;

    let html = `
      <div class="academic-cover">
        <div class="institution">${p.institucion}</div>
        <div class="program">${p.facultad_programa}</div>
        <div class="main-title">${p.titulo}</div>
        <div class="case-study">${p.caso_estudio}</div>
        <div class="subtitle">${p.subtitulo}</div>

        <div class="student-box">
          <div style="font-size: 0.8rem; font-weight: 700; color: #64748b; text-transform: uppercase; margin-bottom: 0.25rem;">Estudiante:</div>
          <div class="student-name">${p.estudiante}</div>
          <div style="font-size: 0.8rem; font-weight: 700; color: #64748b; text-transform: uppercase; margin: 0.75rem 0 0.25rem 0;">Docente:</div>
          <div style="font-size: 1rem; font-weight: 700; color: #334155;">${p.docente}</div>
        </div>

        <div style="font-size: 0.85rem; color: #64748b;">${p.ciudad_fecha}</div>
      </div>
    `;

    // PARTE I
    html += `
      <div class="report-section">
        <h2>${p1.titulo}</h2>
        ${p1.secciones.map(sec => {
          if (sec.kpis) {
            return `
              <h3>${sec.num} ${sec.titulo}</h3>
              <table class="report-table">
                <thead>
                  <tr>
                    <th>Código / KPI</th>
                    <th>Fórmula</th>
                    <th>Unidad</th>
                    <th>Valor Global</th>
                    <th>Utilidad Directiva</th>
                  </tr>
                </thead>
                <tbody>
                  ${sec.kpis.map(k => `
                    <tr>
                      <td><strong>${k.codigo}</strong><br><span style="font-size: 0.78rem;">${k.nombre}</span></td>
                      <td style="font-family: monospace; font-size: 0.8rem;">${k.formula}</td>
                      <td>${k.unidad}</td>
                      <td><strong>${k.valor_global}</strong></td>
                      <td style="font-size: 0.8rem;">${k.utilidad_decisiones}</td>
                    </tr>
                  `).join('')}
                </tbody>
              </table>
            `;
          }
          if (sec.items) {
            return `
              <h3>${sec.num} ${sec.titulo}</h3>
              <ul style="padding-left: 1.5rem; margin-bottom: 1rem;">
                ${sec.items.map(it => `<li style="margin-bottom: 0.5rem;">${it}</li>`).join('')}
              </ul>
            `;
          }
          return `
            <h3>${sec.num} ${sec.titulo}</h3>
            <p style="white-space: pre-line; margin-bottom: 1rem;">${sec.contenido}</p>
          `;
        }).join('')}
      </div>
    `;

    // PARTE II
    html += `
      <div class="report-section">
        <h2>${p2.titulo}</h2>
        ${p2.secciones.map(sec => {
          if (sec.tabla_diccionario) {
            return `
              <h3>${sec.num} ${sec.titulo}</h3>
              <p style="margin-bottom: 1rem;">${sec.descripcion}</p>
              <table class="report-table">
                <thead>
                  <tr>
                    <th>Columna</th>
                    <th>Tipo / Escala</th>
                    <th>Clasificación</th>
                    <th>Descripción Oficial</th>
                    <th>Utilidad en Dashboard</th>
                  </tr>
                </thead>
                <tbody>
                  ${sec.tabla_diccionario.map(v => `
                    <tr>
                      <td><strong>${v.columna}</strong></td>
                      <td>${v.tipo_dato}<br><span style="font-size: 0.75rem; color: #64748b;">${v.escala}</span></td>
                      <td><span style="font-size: 0.78rem; background: #e2e8f0; padding: 0.2rem 0.4rem; border-radius: 4px;">${v.clasificacion}</span></td>
                      <td style="font-size: 0.8rem;">${v.descripcion}</td>
                      <td style="font-size: 0.8rem;">${v.utilidad_dashboard}</td>
                    </tr>
                  `).join('')}
                </tbody>
              </table>
            `;
          }
          if (sec.usuarios) {
            return `
              <h3>${sec.num} ${sec.titulo}</h3>
              ${sec.usuarios.map(u => `
                <div style="background: #f8fafc; border: 1px solid #e2e8f0; padding: 1rem; border-radius: 6px; margin-bottom: 1rem;">
                  <strong style="color: #0f172a; font-size: 0.95rem;">${u.perfil}</strong>
                  <p style="font-size: 0.85rem; margin: 0.35rem 0;"><strong>Rol:</strong> ${u.rol}</p>
                  <p style="font-size: 0.85rem; margin-bottom: 0.35rem;"><strong>Información Requerida:</strong> ${u.informacion_requerida}</p>
                  <p style="font-size: 0.85rem; color: #2563eb;"><strong>Decisiones Clave:</strong> ${Array.isArray(u.decisiones_clave) ? u.decisiones_clave.join('; ') : u.decisiones_clave}</p>
                </div>
              `).join('')}
            `;
          }
          if (sec.requerimientos) {
            return `
              <h3>${sec.num} ${sec.titulo}</h3>
              <table class="report-table">
                <thead>
                  <tr>
                    <th>ID</th>
                    <th>Requerimiento</th>
                    <th>Descripción</th>
                    <th>Prioridad</th>
                  </tr>
                </thead>
                <tbody>
                  ${sec.requerimientos.map(r => `
                    <tr>
                      <td><strong>${r.id}</strong></td>
                      <td><strong>${r.nombre}</strong></td>
                      <td style="font-size: 0.82rem;">${r.descripcion}</td>
                      <td><span style="font-size: 0.75rem; font-weight: 700; color: ${r.prioridad === 'Alta' ? '#dc2626' : '#2563eb'};">${r.prioridad}</span></td>
                    </tr>
                  `).join('')}
                </tbody>
              </table>
            `;
          }
          return `
            <h3>${sec.num} ${sec.titulo}</h3>
            <p style="white-space: pre-line; margin-bottom: 1rem;">${sec.contenido}</p>
          `;
        }).join('')}
      </div>
    `;

    // PARTE III
    html += `
      <div class="report-section">
        <h2>${p3.titulo}</h2>
        ${p3.secciones.map(sec => {
          if (sec.calidad && sec.calidad.length > 0) {
            return `
              <h3>${sec.num} ${sec.titulo}</h3>
              <table class="report-table">
                <thead>
                  <tr>
                    <th>ID</th>
                    <th>Regla de Calidad</th>
                    <th>Variable / Criterio</th>
                    <th>Afectados</th>
                    <th>Estado</th>
                    <th>Tratamiento Aplicado</th>
                  </tr>
                </thead>
                <tbody>
                  ${sec.calidad.map(q => `
                    <tr>
                      <td><strong>${q.id}</strong></td>
                      <td><strong>${q.nombre}</strong><br><span style="font-size: 0.75rem;">${q.descripcion}</span></td>
                      <td style="font-size: 0.78rem;"><strong>${q.variable}:</strong> ${q.criterio}</td>
                      <td>${q.registros_afectados.toLocaleString()} (${q.porcentaje_afectado}%)</td>
                      <td><strong>${q.estado}</strong></td>
                      <td style="font-size: 0.78rem;">${q.accion}</td>
                    </tr>
                  `).join('')}
                </tbody>
              </table>
            `;
          }
          if (sec.variables_derivadas) {
            return `
              <h3>${sec.num} ${sec.titulo}</h3>
              <table class="report-table">
                <thead>
                  <tr>
                    <th>ID / Variable</th>
                    <th>Fórmula de Cálculo</th>
                    <th>Tipo de Dato</th>
                    <th>Utilidad Analítica</th>
                  </tr>
                </thead>
                <tbody>
                  ${sec.variables_derivadas.map(v => `
                    <tr>
                      <td><strong>${v.id}</strong><br>${v.nombre}</td>
                      <td style="font-family: monospace; font-size: 0.8rem;">${v.formula}</td>
                      <td>${v.tipo_dato}</td>
                      <td style="font-size: 0.8rem;">${v.utilidad}</td>
                    </tr>
                  `).join('')}
                </tbody>
              </table>
            `;
          }
          if (sec.items) {
            return `
              <h3>${sec.num} ${sec.titulo}</h3>
              <ul style="padding-left: 1.5rem; margin-bottom: 1rem;">
                ${sec.items.map(it => `<li style="margin-bottom: 0.5rem;">${it}</li>`).join('')}
              </ul>
            `;
          }
          return `
            <h3>${sec.num} ${sec.titulo}</h3>
            <p style="white-space: pre-line; margin-bottom: 1rem;">${sec.contenido}</p>
          `;
        }).join('')}
      </div>
    `;

    // PARTE IV
    html += `
      <div class="report-section">
        <h2>${p4.titulo}</h2>
        ${p4.secciones.map(sec => {
          if (sec.preguntas) {
            return `
              <h3>${sec.num} ${sec.titulo}</h3>
              ${sec.preguntas.map(q => `
                <div style="background: #f8fafc; border-left: 4px solid #0284c7; padding: 1rem; margin-bottom: 1.25rem; border-radius: 4px;">
                  <strong style="color: #0f172a; font-size: 1rem;">${q.id}: ${q.pregunta}</strong>
                  <p style="font-size: 0.82rem; margin: 0.35rem 0;"><strong>Visualización Recomendada:</strong> ${q.visualizacion}</p>
                  <p style="font-size: 0.85rem; margin-bottom: 0.35rem;"><strong>Resultado con Datos Reales:</strong> ${q.resultado_real}</p>
                  <p style="font-size: 0.85rem; margin-bottom: 0.35rem; color: #059669;"><strong>Principal Hallazgo:</strong> ${q.hallazgos}</p>
                  <p style="font-size: 0.85rem; color: #2563eb;"><strong>Utilidad Directiva:</strong> ${q.utilidad_decisiones}</p>
                </div>
              `).join('')}
            `;
          }
          if (sec.storyboard) {
            return `
              <h3>${sec.num} ${sec.titulo}</h3>
              ${sec.storyboard.map(sb => `
                <div style="border: 1px solid #e2e8f0; padding: 1rem; border-radius: 6px; margin-bottom: 1rem;">
                  <span style="font-size: 0.75rem; font-weight: 700; color: #2563eb; text-transform: uppercase;">${sb.nivel}</span>
                  <h4 style="font-size: 1.05rem; margin: 0.25rem 0;">${sb.titulo}</h4>
                  <p style="font-size: 0.85rem; margin-bottom: 0.35rem;"><strong>Objetivo:</strong> ${sb.objetivo}</p>
                  <p style="font-size: 0.85rem; margin-bottom: 0.35rem;"><strong>Componentes:</strong> ${sb.componentes.join('; ')}</p>
                  <p style="font-size: 0.85rem; color: #059669;"><strong>Decisión que Apoya:</strong> ${sb.decision_apoyada}</p>
                </div>
              `).join('')}
            `;
          }
          return `
            <h3>${sec.num} ${sec.titulo}</h3>
            <p style="white-space: pre-line; margin-bottom: 1rem;">${sec.contenido}</p>
          `;
        }).join('')}
      </div>
    `;

    // CONCLUSIONES
    html += `
      <div class="report-section">
        <h2>${conc.titulo}</h2>
        <ul style="padding-left: 1.5rem;">
          ${conc.items.map(c => `<li style="margin-bottom: 0.85rem; line-height: 1.6;">${c}</li>`).join('')}
        </ul>
      </div>
    `;

    container.innerHTML = html;
  }
};
