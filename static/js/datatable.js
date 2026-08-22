/**
 * ==============================================================================
 * AERONÁUTICA CIVIL DE COLOMBIA - SISTEMA BI & ANALÍTICA DE DATOS
 * MÓDULO DEL EXPLORADOR TABULAR DE DATOS CON PAGINACIÓN Y BÚSQUEDA
 * Estudiante: ANDRES FELIPE TEJEDOR FIGUEROA
 * ==============================================================================
 */

const DataTableModule = {
  state: {
    page: 1,
    page_size: 50,
    sort_by: 'Año',
    sort_order: 'DESC',
    search: '',
    ano: 'all',
    trafico: 'all',
    tipo_vuelo: 'all'
  },

  searchTimeout: null,

  init() {
    this.bindEvents();
    this.fetchData();
  },

  bindEvents() {
    // Búsqueda en vivo
    const searchInput = document.getElementById('table-search-input');
    if (searchInput) {
      searchInput.addEventListener('input', (e) => {
        clearTimeout(this.searchTimeout);
        this.searchTimeout = setTimeout(() => {
          this.state.search = e.target.value;
          this.state.page = 1;
          this.fetchData();
        }, 300);
      });
    }

    // Filtros de tabla
    const selAno = document.getElementById('table-filter-ano');
    if (selAno) {
      selAno.addEventListener('change', (e) => {
        this.state.ano = e.target.value;
        this.state.page = 1;
        this.fetchData();
      });
    }

    const selTrafico = document.getElementById('table-filter-trafico');
    if (selTrafico) {
      selTrafico.addEventListener('change', (e) => {
        this.state.trafico = e.target.value;
        this.state.page = 1;
        this.fetchData();
      });
    }

    const selPageSize = document.getElementById('table-page-size');
    if (selPageSize) {
      selPageSize.addEventListener('change', (e) => {
        this.state.page_size = parseInt(e.target.value);
        this.state.page = 1;
        this.fetchData();
      });
    }

    // Botones de paginación
    const btnPrev = document.getElementById('btn-page-prev');
    if (btnPrev) {
      btnPrev.addEventListener('click', () => {
        if (this.state.page > 1) {
          this.state.page--;
          this.fetchData();
        }
      });
    }

    const btnNext = document.getElementById('btn-page-next');
    if (btnNext) {
      btnNext.addEventListener('click', () => {
        this.state.page++;
        this.fetchData();
      });
    }

    // Botón de exportación CSV
    const btnExport = document.getElementById('btn-export-csv');
    if (btnExport) {
      btnExport.addEventListener('click', () => {
        const params = new URLSearchParams();
        if (this.state.ano !== 'all') params.append('ano', this.state.ano);
        if (this.state.trafico !== 'all') params.append('trafico', this.state.trafico);
        if (this.state.search) params.append('search', this.state.search);
        params.append('limit', '10000');
        window.location.href = `/api/export/csv?${params.toString()}`;
      });
    }

    // Ordenamiento por encabezados
    document.querySelectorAll('.data-table th[data-sort]').forEach(th => {
      th.addEventListener('click', () => {
        const col = th.getAttribute('data-sort');
        if (this.state.sort_by === col) {
          this.state.sort_order = this.state.sort_order === 'ASC' ? 'DESC' : 'ASC';
        } else {
          this.state.sort_by = col;
          this.state.sort_order = 'DESC';
        }
        this.fetchData();
      });
    });
  },

  async fetchData() {
    try {
      const params = new URLSearchParams({
        page: this.state.page,
        page_size: this.state.page_size,
        sort_by: this.state.sort_by,
        sort_order: this.state.sort_order
      });

      if (this.state.ano !== 'all') params.append('ano', this.state.ano);
      if (this.state.trafico !== 'all') params.append('trafico', this.state.trafico);
      if (this.state.search) params.append('search', this.state.search);

      const res = await fetch(`/api/data?${params.toString()}`);
      const data = await res.json();

      this.renderTable(data.items);
      this.renderPagination(data);
    } catch (err) {
      console.error('Error cargando datos de tabla:', err);
    }
  },

  renderTable(items) {
    const tbody = document.getElementById('raw-data-tbody');
    if (!tbody || !items) return;

    tbody.innerHTML = items.map(row => `
      <tr>
        <td style="font-weight: 700; color: var(--accent-cyan);">${row.Año}</td>
        <td>${row.Mes_Nombre} (${row.Mes})</td>
        <td><strong>${row.Empresa}</strong> <span style="font-size: 0.75rem; color: var(--text-muted);">(${row.Sigla})</span></td>
        <td><span class="badge badge-info">${row.Origen}</span> ${row.Ciudad_Origen}</td>
        <td><span class="badge badge-info">${row.Destino}</span> ${row.Ciudad_Destino}</td>
        <td><span class="badge ${row.Trafico === 'N' ? 'badge-success' : 'badge-warning'}">${row.Trafico}</span></td>
        <td>${row.Tipo_Vuelo}</td>
        <td style="font-weight: 600; text-align: right;">${row.Pasajeros.toLocaleString()}</td>
        <td style="text-align: right;">${row.Carga_Kg.toLocaleString()} Kg</td>
        <td style="text-align: right; color: var(--accent-emerald);">${row.Carga_Ton.toFixed(2)} Ton</td>
      </tr>
    `).join('');
  },

  renderPagination(data) {
    const info = document.getElementById('table-page-info');
    if (info) {
      const start = (data.page - 1) * data.page_size + 1;
      const end = Math.min(data.page * data.page_size, data.total_records);
      info.innerText = `Mostrando ${start.toLocaleString()} - ${end.toLocaleString()} de ${data.total_records.toLocaleString()} registros (Página ${data.page} de ${data.total_pages.toLocaleString()})`;
    }

    const btnPrev = document.getElementById('btn-page-prev');
    if (btnPrev) btnPrev.disabled = data.page <= 1;

    const btnNext = document.getElementById('btn-page-next');
    if (btnNext) btnNext.disabled = data.page >= data.total_pages;
  }
};
