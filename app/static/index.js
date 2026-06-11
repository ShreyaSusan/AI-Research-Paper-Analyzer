// Application State
const state = {
    currentScreen: 'home',
    projects: [],
    activeProjectId: null,
    activeProject: null,
    activeProjectStats: null,
    activeBatches: [],
    activeBatchId: null,
    activeBatch: null,
    activePapers: [],
    activePaperId: null,
    activePaper: null,
    activePaperAnalysis: null,
    activeGaps: [],
    activeComparison: null
};

// Base URL configuration (uses relative paths)
const API_BASE = '';

// On Page Load
document.addEventListener('DOMContentLoaded', () => {
    // Initialise Lucide icons
    lucide.createIcons();
    // Load initial screen
    navigateTo('home');
});

// Toast System
function showToast(message, type = 'success') {
    const container = document.getElementById('toast-container');
    const toast = document.createElement('div');
    toast.className = `toast ${type}`;
    
    let iconName = 'check-circle';
    if (type === 'error') iconName = 'alert-octagon';
    else if (type === 'info') iconName = 'info';

    toast.innerHTML = `
        <div class="toast-icon"><i data-lucide="${iconName}"></i></div>
        <div class="toast-text">${message}</div>
    `;
    container.appendChild(toast);
    lucide.createIcons({attrs: {"data-lucide": iconName}});
    
    // Auto remove
    setTimeout(() => {
        toast.style.opacity = '0';
        toast.style.transform = 'translateY(10px)';
        setTimeout(() => toast.remove(), 300);
    }, 4000);
}

// Modal Handlers
function openModal(modalId) {
    const overlay = document.getElementById(modalId);
    if (overlay) {
        overlay.classList.add('active');
        document.body.style.overflow = 'hidden';
    }
}

function closeModal(modalId) {
    const overlay = document.getElementById(modalId);
    if (overlay) {
        overlay.classList.remove('active');
        document.body.style.overflow = '';
    }
}

function showAboutModal() {
    openModal('modal-about');
}

// Routing & Screen Navigation
async function navigateTo(screenId, params = {}) {
    // 1. Hide all screens
    const screens = document.querySelectorAll('.screen-view');
    screens.forEach(s => s.classList.remove('active'));

    // Update active class in navbar
    const navItems = document.querySelectorAll('.nav-item');
    navItems.forEach(item => item.classList.remove('active'));
    
    if (screenId === 'home') {
        document.querySelector('.nav-item[onclick*="home"]').classList.add('active');
    } else if (screenId === 'projects') {
        document.querySelector('.nav-item[onclick*="projects"]').classList.add('active');
        // projects link goes to home project list in this SPA
        screenId = 'home';
    }

    // 2. Show requested screen
    const targetScreen = document.getElementById(`screen-${screenId}`);
    if (targetScreen) {
        targetScreen.classList.add('active');
    }
    state.currentScreen = screenId;

    // 3. Load screen-specific data
    try {
        if (screenId === 'home') {
            await fetchProjects();
        } else if (screenId === 'project-upload') {
            if (params.projectId) {
                state.activeProjectId = params.projectId;
            }
            await loadProjectUploadFlowData();
        } else if (screenId === 'project') {
            if (params.projectId) {
                state.activeProjectId = params.projectId;
            }
            await loadProjectDashboardData();
        } else if (screenId === 'batches') {
            await loadBatchesData();
        } else if (screenId === 'papers') {
            if (params.batchId) {
                state.activeBatchId = params.batchId;
            }
            await loadPapersData();
        } else if (screenId === 'paper-summary') {
            if (params.paperId) {
                state.activePaperId = params.paperId;
            }
            await loadPaperSummaryData();
        } else if (screenId === 'gaps') {
            await loadGapsData();
        }
    } catch (err) {
        console.error(`Error loading screen ${screenId}:`, err);
        showToast(`Failed to load screen data: ${err.message}`, 'error');
    }
    
    // Re-initialize Lucide icons for dynamically added contents
    lucide.createIcons();
}

// API Call Wrappers
async function apiCall(endpoint, options = {}) {
    const url = `${API_BASE}${endpoint}`;
    const response = await fetch(url, options);
    if (!response.ok) {
        let errorMsg = `Server responded with ${response.status}`;
        try {
            const errData = await response.json();
            errorMsg = errData.detail || errData.message || errorMsg;
        } catch (_) {}
        throw new Error(errorMsg);
    }
    return response.json();
}

// ==========================================
// SCREEN 1: HOME PAGE
// ==========================================
async function fetchProjects() {
    const grid = document.getElementById('projects-grid');
    grid.innerHTML = '<div class="loading-state"><div class="spinner"></div><p>Loading your research projects...</p></div>';
    
    try {
        const projects = await apiCall('/projects');
        state.projects = projects;
        
        if (projects.length === 0) {
            grid.innerHTML = `
                <div class="loading-state">
                    <i data-lucide="folder" style="width: 48px; height: 48px; color: var(--text-muted); margin-bottom: 1rem;"></i>
                    <p>No research projects found. Create a project to get started!</p>
                </div>
            `;
            lucide.createIcons();
            return;
        }

        // Render project cards
        grid.innerHTML = '';
        for (const p of projects) {
            // Fetch stats for each project to show count totals
            let statsStr = 'Loading stats...';
            try {
                const stats = await apiCall(`/projects/${p.project_id}/stats`);
                statsStr = `${stats.batch_count} Batches • ${stats.paper_count} Papers • ${stats.gap_count} Gaps`;
            } catch (err) {
                statsStr = 'Error loading stats';
            }

            const card = document.createElement('div');
            card.className = 'card';
            card.onclick = () => navigateTo('project-upload', { projectId: p.project_id });
            card.innerHTML = `
                <div>
                    <div class="card-top">
                        <div class="card-icon"><i data-lucide="folder"></i></div>
                        <div style="display: flex; gap: 0.5rem; align-items: center;" class="card-actions-wrapper">
                            <i data-lucide="chevron-right" class="card-arrow"></i>
                        </div>
                    </div>
                    <div class="card-title">${escapeHTML(p.title)}</div>
                    <div class="card-desc">${escapeHTML(p.description || 'No description.')}</div>
                </div>
                <div class="card-meta mt-6">
                    <span class="meta-label">${statsStr}</span>
                </div>
            `;
            
            // Create delete button dynamically and bind real event listener
            const deleteBtn = document.createElement('button');
            deleteBtn.className = 'delete-card-btn';
            deleteBtn.title = 'Delete Project';
            deleteBtn.innerHTML = '<i data-lucide="trash-2"></i>';
            deleteBtn.addEventListener('click', (e) => {
                e.stopPropagation();
                confirmDeleteProject(p.project_id, p.title);
            });
            const actionsWrapper = card.querySelector('.card-actions-wrapper');
            actionsWrapper.insertBefore(deleteBtn, actionsWrapper.firstChild);

            grid.appendChild(card);
        }
        lucide.createIcons();
    } catch (err) {
        grid.innerHTML = `<div class="loading-state"><p class="text-error">Error: ${err.message}</p></div>`;
    }
}

async function handleCreateProject(event) {
    event.preventDefault();
    const titleInput = document.getElementById('project-title-input');
    const descInput = document.getElementById('project-description-input');
    
    try {
        const newProject = await apiCall('/projects', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
                title: titleInput.value,
                description: descInput.value
            })
        });
        
        showToast(`Project "${newProject.title}" created successfully!`);
        closeModal('modal-create-project');
        titleInput.value = '';
        descInput.value = '';
        navigateTo('home');
    } catch (err) {
        showToast(err.message, 'error');
    }
}

// ==========================================
// SCREEN 2: PROJECT DASHBOARD
// ==========================================
async function loadProjectDashboardData() {
    // 1. Fetch Project Details
    const project = await apiCall(`/projects/${state.activeProjectId}`);
    state.activeProject = project;
    document.getElementById('project-title').textContent = project.title;
    document.getElementById('project-description').textContent = project.description || 'No description provided.';
    
    // Set breadcrumbs & back labels
    document.getElementById('batches-project-title').textContent = `${project.title} - Batches`;
    document.getElementById('batches-back-label').textContent = `Back to ${project.title}`;
    document.getElementById('gaps-project-title').textContent = `${project.title} - Research Gaps`;
    document.getElementById('gaps-back-label').textContent = `Back to ${project.title}`;

    // 2. Fetch Stats
    await refreshProjectStats();

    // 3. Load preview columns
    await loadGapsPreview();
    await loadOpportunitiesPreview();
    await loadComparisonPreview();
}

async function refreshProjectStats() {
    const stats = await apiCall(`/projects/${state.activeProjectId}/stats`);
    state.activeProjectStats = stats;
    
    document.getElementById('stat-batches').textContent = stats.batch_count;
    document.getElementById('stat-papers').textContent = stats.paper_count;
    document.getElementById('stat-gaps').textContent = stats.gap_count;
    document.getElementById('stat-opportunities').textContent = stats.gap_count; // sync opportunities to gap count or analysis count
}

async function loadGapsPreview() {
    const list = document.getElementById('preview-gaps-list');
    list.innerHTML = '<div class="spinner" style="width: 20px; height: 20px; margin: 1rem auto;"></div>';
    
    try {
        const gaps = await apiCall(`/projects/${state.activeProjectId}/gaps`);
        state.activeGaps = gaps;
        
        if (gaps.length === 0) {
            list.innerHTML = '<li class="empty-list">No gaps found. Generate gaps to find research limits.</li>';
            return;
        }

        list.innerHTML = '';
        // Show top 3 gaps in preview
        gaps.slice(0, 3).forEach(gap => {
            const li = document.createElement('li');
            li.className = 'preview-item';
            li.onclick = () => viewGapDetails(gap.gap_id);
            li.innerHTML = `
                <div>
                    <div class="preview-item-text">${escapeHTML(gap.title)}</div>
                    <div class="preview-item-sub">${escapeHTML(gap.description)}</div>
                </div>
                <div class="preview-item-tag high">${gap.supporting_paper_count} Papers</div>
            `;
            list.appendChild(li);
        });
    } catch (err) {
        list.innerHTML = `<li class="empty-list">Error loading gaps: ${err.message}</li>`;
    }
}

async function loadOpportunitiesPreview() {
    const list = document.getElementById('preview-opportunities-list');
    
    // We can infer opportunities from comparison future work, or show default suggestions
    try {
        const comparison = await apiCall(`/projects/${state.activeProjectId}/comparison`);
        state.activeComparison = comparison;
        
        if (comparison && comparison.future_work_comparison) {
            list.innerHTML = '';
            // Parse lines of future work
            const lines = comparison.future_work_comparison.split('\n')
                .map(l => l.replace(/^[-*+\d.\s]+/, '').trim())
                .filter(l => l.length > 5);
                
            if (lines.length === 0) {
                list.innerHTML = '<li class="empty-list">No opportunities found yet.</li>';
                return;
            }
            
            lines.slice(0, 3).forEach(line => {
                const li = document.createElement('li');
                li.className = 'preview-item';
                li.onclick = () => viewDetailedComparison();
                li.innerHTML = `
                    <div>
                        <div class="preview-item-text" style="font-weight: 500;">${escapeHTML(line)}</div>
                    </div>
                `;
                list.appendChild(li);
            });
        } else {
            list.innerHTML = '<li class="empty-list">No opportunities found yet. Generate Comparison to find them.</li>';
        }
    } catch (err) {
        list.innerHTML = '<li class="empty-list">Generate Comparison to compile future opportunities.</li>';
    }
}

async function loadComparisonPreview() {
    const summaryDiv = document.getElementById('preview-comparison-summary');
    const btn = document.getElementById('btn-generate-comparison');
    
    try {
        const comparison = await apiCall(`/projects/${state.activeProjectId}/comparison`);
        state.activeComparison = comparison;
        
        if (comparison && comparison.methodology_comparison) {
            btn.innerHTML = '<i data-lucide="refresh-cw"></i><span>Regenerate Comparison</span>';
            // Extract the first paragraph as a preview
            const paragraphs = comparison.methodology_comparison.split('\n\n').filter(p => p.trim().length > 0);
            summaryDiv.innerHTML = `<p>${escapeHTML(paragraphs[0] || 'Comparison generated successfully.')}</p>`;
        } else {
            btn.innerHTML = '<i data-lucide="git-pull-request"></i><span>Generate Comparison</span>';
            summaryDiv.innerHTML = '<p class="empty-list">No methodology comparison generated yet. Click "Generate Comparison" to aggregate paper insights.</p>';
        }
    } catch (err) {
        btn.innerHTML = '<i data-lucide="git-pull-request"></i><span>Generate Comparison</span>';
        summaryDiv.innerHTML = '<p class="empty-list">No methodology comparison generated yet. Click "Generate Comparison" to aggregate paper insights.</p>';
    }
    lucide.createIcons();
}

async function triggerGenerateGaps() {
    showToast('Extracting research gaps from literature. This can take a minute...', 'info');
    try {
        await apiCall(`/projects/${state.activeProjectId}/generate-gaps`, { method: 'POST' });
        showToast('Research gaps generated successfully!');
        await refreshProjectStats();
        await loadGapsPreview();
        if (state.currentScreen === 'gaps') {
            await loadGapsData();
        }
    } catch (err) {
        showToast(`Failed to generate gaps: ${err.message}`, 'error');
    }
}

async function triggerGenerateComparison() {
    showToast('Compiling methodology comparison across papers. Please wait...', 'info');
    try {
        await apiCall(`/projects/${state.activeProjectId}/compare`, { method: 'POST' });
        showToast('Methodology comparison updated!');
        await refreshProjectStats();
        await loadComparisonPreview();
        await loadOpportunitiesPreview();
    } catch (err) {
        showToast(`Failed to generate comparison: ${err.message}`, 'error');
    }
}

function backToProjectDashboard() {
    navigateTo('project', { projectId: state.activeProjectId });
}

// ==========================================
// SCREEN 3: BATCHES IN PROJECT
// ==========================================
async function loadBatchesData() {
    const list = document.getElementById('batches-list');
    list.innerHTML = '<div class="loading-state"><div class="spinner"></div><p>Loading project batches...</p></div>';
    
    try {
        // Fetch batches mapped to this project via the papers router
        const batches = await apiCall(`/papers/${state.activeProjectId}/batches`);
        state.activeBatches = batches;
        
        if (batches.length === 0) {
            list.innerHTML = `
                <div class="loading-state">
                    <i data-lucide="layers" style="width: 48px; height: 48px; color: var(--text-muted); margin-bottom: 1rem;"></i>
                    <p>No batches found in this project. Create one to organize papers!</p>
                </div>
            `;
            lucide.createIcons();
            return;
        }

        list.innerHTML = '';
        for (const b of batches) {
            // Get papers count in this batch
            let papersCountStr = 'Loading papers...';
            try {
                const papers = await apiCall(`/batches/${b.batch_id}/papers`);
                papersCountStr = `${papers.length} Papers`;
            } catch (err) {
                papersCountStr = 'Error fetching papers';
            }

            const card = document.createElement('div');
            card.className = 'card';
            card.onclick = () => navigateTo('papers', { batchId: b.batch_id });
            card.innerHTML = `
                <div>
                    <div class="card-top">
                        <div class="card-icon" style="background: rgba(59, 130, 246, 0.1); color: var(--blue);"><i data-lucide="folder"></i></div>
                        <div style="display: flex; gap: 0.5rem; align-items: center;" class="card-actions-wrapper">
                            <i data-lucide="chevron-right" class="card-arrow"></i>
                        </div>
                    </div>
                    <div class="card-title">${escapeHTML(b.batch_name)}</div>
                </div>
                <div class="card-meta mt-6">
                    <span class="meta-label">${papersCountStr}</span>
                </div>
            `;

            // Create delete button dynamically and bind real event listener
            const deleteBtn = document.createElement('button');
            deleteBtn.className = 'delete-card-btn';
            deleteBtn.title = 'Delete Batch';
            deleteBtn.innerHTML = '<i data-lucide="trash-2"></i>';
            deleteBtn.addEventListener('click', (e) => {
                e.stopPropagation();
                confirmDeleteBatch(b.batch_id, b.batch_name);
            });
            const actionsWrapper = card.querySelector('.card-actions-wrapper');
            actionsWrapper.insertBefore(deleteBtn, actionsWrapper.firstChild);

            list.appendChild(card);
        }
        lucide.createIcons();
    } catch (err) {
        list.innerHTML = `<div class="loading-state"><p class="text-error">Error: ${err.message}</p></div>`;
    }
}

async function handleCreateBatch(event) {
    event.preventDefault();
    const nameInput = document.getElementById('batch-name-input');
    
    try {
        const newBatch = await apiCall('/batches', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
                project_id: state.activeProjectId,
                batch_name: nameInput.value
            })
        });
        
        showToast(`Batch "${newBatch.batch_name}" added successfully!`);
        closeModal('modal-add-batch');
        nameInput.value = '';
        await loadBatchesData();
    } catch (err) {
        showToast(err.message, 'error');
    }
}

// ==========================================
// SCREEN 4: PAPERS IN BATCH
// ==========================================
async function loadPapersData() {
    const list = document.getElementById('papers-list');
    list.innerHTML = '<div class="loading-state"><div class="spinner"></div><p>Loading papers...</p></div>';
    
    // Fetch active batch details
    const batch = await apiCall(`/batches/${state.activeBatchId}`);
    state.activeBatch = batch;
    
    document.getElementById('papers-batch-title').textContent = batch.batch_name;
    document.getElementById('papers-back-label').textContent = `Back to Batches`;
    document.getElementById('paper-summary-back-label').textContent = `Back to ${batch.batch_name}`;

    try {
        const papers = await apiCall(`/batches/${state.activeBatchId}/papers`);
        state.activePapers = papers;
        
        document.getElementById('papers-batch-subtitle').textContent = `${papers.length} Papers in this batch`;
        
        if (papers.length === 0) {
            list.innerHTML = `
                <div class="loading-state">
                    <i data-lucide="file-text" style="width: 48px; height: 48px; color: var(--text-muted); margin-bottom: 1rem;"></i>
                    <p>No papers in this batch yet. Upload a PDF paper!</p>
                </div>
            `;
            lucide.createIcons();
            return;
        }

        list.innerHTML = '';
        papers.forEach((p, idx) => {
            const card = document.createElement('div');
            card.className = 'paper-card';
            card.onclick = () => navigateTo('paper-summary', { paperId: p.paper_id });
            card.innerHTML = `
                <div class="paper-card-left">
                    <span class="paper-index" style="color: var(--text-muted); font-weight: bold; margin-right: 0.5rem;">${idx + 1}.</span>
                    <div class="paper-icon"><i data-lucide="file-text"></i></div>
                    <div>
                        <div class="paper-title">${escapeHTML(p.title)}</div>
                        <div class="paper-author">Paper ID: ${p.paper_id}</div>
                    </div>
                </div>
                <div style="display: flex; gap: 0.5rem; align-items: center;" class="card-actions-wrapper">
                    <i data-lucide="chevron-right" class="card-arrow"></i>
                </div>
            `;

            // Create delete button dynamically and bind real event listener
            const deleteBtn = document.createElement('button');
            deleteBtn.className = 'delete-card-btn';
            deleteBtn.title = 'Delete Paper';
            deleteBtn.innerHTML = '<i data-lucide="trash-2"></i>';
            deleteBtn.addEventListener('click', (e) => {
                e.stopPropagation();
                confirmDeletePaper(p.paper_id, p.title, 'papers');
            });
            const actionsWrapper = card.querySelector('.card-actions-wrapper');
            actionsWrapper.insertBefore(deleteBtn, actionsWrapper.firstChild);

            list.appendChild(card);
        });
        lucide.createIcons();
    } catch (err) {
        list.innerHTML = `<div class="loading-state"><p class="text-error">Error: ${err.message}</p></div>`;
    }
}

async function handleUploadPaper(event) {
    event.preventDefault();
    const titleInput = document.getElementById('paper-title-input');
    const fileInput = document.getElementById('paper-file-input');
    const btn = document.getElementById('btn-submit-upload');
    
    if (fileInput.files.length === 0) {
        showToast('Please select a PDF file.', 'error');
        return;
    }
    
    const file = fileInput.files[0];
    const formData = new FormData();
    formData.append('uploaded_file', file);
    if (titleInput.value) {
        formData.append('title', titleInput.value); // If backend supports it. (Fallback: filename is title)
    }
    
    btn.disabled = true;
    btn.textContent = 'Uploading...';
    showToast('Uploading paper...', 'info');
    
    try {
        await apiCall(`/papers/upload/${state.activeBatchId}`, {
            method: 'POST',
            body: formData
        });
        
        showToast('Paper uploaded successfully!');
        closeModal('modal-upload-paper');
        titleInput.value = '';
        fileInput.value = '';
        await loadPapersData();
    } catch (err) {
        showToast(err.message, 'error');
    } finally {
        btn.disabled = false;
        btn.textContent = 'Upload';
    }
}

async function triggerAnalyzeBatch() {
    const btn = document.getElementById('btn-analyze-batch');
    btn.disabled = true;
    btn.innerHTML = '<div class="spinner" style="width: 16px; height: 16px; border-width: 2px; margin: 0;"></div>&nbsp;<span>Analyzing...</span>';
    showToast('Analyzing all papers in this batch. This triggers agent workflows and will take some time...', 'info');
    
    try {
        const result = await apiCall(`/batches/${state.activeBatchId}/analyze`, { method: 'POST' });
        showToast(`Batch analysis completed: Analyzed ${result.analyzed_count}, Skipped ${result.skipped_count}, Failed ${result.failed_count}`);
        await loadPapersData();
    } catch (err) {
        showToast(`Batch analysis failed: ${err.message}`, 'error');
    } finally {
        btn.disabled = false;
        btn.innerHTML = '<i data-lucide="cpu"></i><span>Analyze Batch</span>';
        lucide.createIcons();
    }
}

// ==========================================
// SCREEN 5: PAPER SUMMARY
// ==========================================
async function loadPaperSummaryData() {
    // Fetch paper metadata
    const paper = await apiCall(`/papers/${state.activePaperId}`);
    state.activePaper = paper;
    
    document.getElementById('paper-detail-title').textContent = paper.title;
    document.getElementById('paper-detail-authors').textContent = `File Location: ${paper.file_path}`;

    // Load tabs contents
    const summaryTxt = document.getElementById('paper-summary-content');
    const methodologyTxt = document.getElementById('paper-methodology-content');
    const limitationsList = document.getElementById('paper-limitations-list');
    const futureworkList = document.getElementById('paper-futurework-list');
    const keywordsContainer = document.getElementById('paper-keywords-container');

    summaryTxt.innerHTML = '<div class="spinner" style="width: 30px; height: 30px; margin: 2rem auto;"></div>';
    
    try {
        const analysis = await apiCall(`/papers/${state.activePaperId}/analysis`);
        state.activePaperAnalysis = analysis;
        
        summaryTxt.textContent = analysis.summary || 'No summary compiled.';
        methodologyTxt.textContent = analysis.methodology || 'No methodology benchmarking compiled.';
        
        // Limitations
        limitationsList.innerHTML = '';
        if (analysis.limitations && analysis.limitations.length > 0) {
            analysis.limitations.forEach(lim => {
                const li = document.createElement('li');
                li.textContent = lim;
                limitationsList.appendChild(li);
            });
        } else {
            limitationsList.innerHTML = '<li class="empty-list">No limitations recorded.</li>';
        }

        // Future work
        futureworkList.innerHTML = '';
        if (analysis.future_work && analysis.future_work.length > 0) {
            analysis.future_work.forEach(fw => {
                const li = document.createElement('li');
                li.textContent = fw;
                futureworkList.appendChild(li);
            });
        } else {
            futureworkList.innerHTML = '<li class="empty-list">No proposed future work recorded.</li>';
        }

        // Keywords
        keywordsContainer.innerHTML = '';
        if (analysis.keywords && analysis.keywords.length > 0) {
            analysis.keywords.forEach(kw => {
                const span = document.createElement('span');
                span.className = 'keyword-tag';
                span.textContent = kw;
                keywordsContainer.appendChild(span);
            });
        } else {
            keywordsContainer.innerHTML = '<span class="keyword-tag">None</span>';
        }
    } catch (err) {
        summaryTxt.innerHTML = `<p class="empty-list">Paper has not been analyzed yet. Run analysis to extract details. Error: ${err.message}</p>`;
        methodologyTxt.textContent = 'Not analyzed.';
        limitationsList.innerHTML = '<li class="empty-list">Not analyzed.</li>';
        futureworkList.innerHTML = '<li class="empty-list">Not analyzed.</li>';
        keywordsContainer.innerHTML = '<span class="keyword-tag">None</span>';
    }
}

async function triggerAnalyzeSinglePaper() {
    const btn = document.getElementById('btn-reanalyze-paper');
    btn.disabled = true;
    btn.textContent = 'Analyzing...';
    showToast('Analyzing paper structure...', 'info');
    
    try {
        await apiCall(`/papers/${state.activePaperId}/analyze`, { method: 'POST' });
        showToast('Paper analyzed successfully!');
        await loadPaperSummaryData();
    } catch (err) {
        showToast(`Analysis failed: ${err.message}`, 'error');
    } finally {
        btn.disabled = false;
        btn.textContent = 'Re-analyze';
    }
}

function downloadCurrentPaper() {
    const url = `${API_BASE}/papers/${state.activePaperId}/download`;
    window.open(url, '_blank');
}

function switchTab(evt, tabId) {
    // Get all tab elements and reset active classes
    const tabPanes = document.querySelectorAll('.tab-pane');
    tabPanes.forEach(pane => pane.classList.remove('active'));
    
    const tabBtns = document.querySelectorAll('.tab-btn');
    tabBtns.forEach(btn => btn.classList.remove('active'));
    
    // Set clicked tab active
    document.getElementById(tabId).classList.add('active');
    evt.currentTarget.classList.add('active');
}

// ==========================================
// SCREEN 6: RESEARCH GAPS (ALL)
// ==========================================
async function loadGapsData() {
    const grid = document.getElementById('gaps-list');
    grid.innerHTML = '<div class="loading-state"><div class="spinner"></div><p>Loading research gaps...</p></div>';
    
    try {
        const gaps = await apiCall(`/projects/${state.activeProjectId}/gaps`);
        state.activeGaps = gaps;
        
        if (gaps.length === 0) {
            grid.innerHTML = `
                <div class="loading-state" style="grid-column: 1/-1;">
                    <i data-lucide="alert-triangle" style="width: 48px; height: 48px; color: var(--text-muted); margin-bottom: 1rem;"></i>
                    <p>No research gaps compiled yet. Click "Generate/Refresh Gaps" to analyze your project literature!</p>
                </div>
            `;
            lucide.createIcons();
            return;
        }

        grid.innerHTML = '';
        gaps.forEach(gap => {
            const card = document.createElement('div');
            card.className = 'card';
            card.onclick = () => viewGapDetails(gap.gap_id);
            card.innerHTML = `
                <div>
                    <div class="card-top">
                        <div class="card-icon" style="background: rgba(245, 158, 11, 0.1); color: var(--amber);"><i data-lucide="alert-triangle"></i></div>
                        <i data-lucide="chevron-right" class="card-arrow"></i>
                    </div>
                    <div class="card-title">${escapeHTML(gap.title)}</div>
                    <div class="card-desc" style="-webkit-line-clamp: 3;">${escapeHTML(gap.description)}</div>
                </div>
                <div class="card-meta mt-6">
                    <span class="preview-item-tag high">${gap.supporting_paper_count} Papers</span>
                </div>
            `;
            grid.appendChild(card);
        });
        lucide.createIcons();
    } catch (err) {
        grid.innerHTML = `<div class="loading-state"><p class="text-error">Error: ${err.message}</p></div>`;
    }
}

async function viewGapDetails(gapId) {
    openModal('modal-evidence');
    
    const title = document.getElementById('evidence-gap-title');
    const desc = document.getElementById('evidence-gap-desc');
    const explanation = document.getElementById('evidence-gap-explanation');
    const list = document.getElementById('evidence-papers-list');
    
    title.textContent = 'Loading Gap details...';
    desc.textContent = '';
    explanation.textContent = '';
    list.innerHTML = '<div class="spinner" style="width: 25px; height: 25px; margin: 1.5rem auto;"></div>';
    
    try {
        const evidence = await apiCall(`/gaps/${gapId}/evidence`);
        title.textContent = evidence.title;
        desc.textContent = evidence.description;
        explanation.textContent = evidence.explanation || 'No detailed explanation compiled.';
        
        list.innerHTML = '';
        if (evidence.supporting_papers && evidence.supporting_papers.length > 0) {
            evidence.supporting_papers.forEach(p => {
                const item = document.createElement('div');
                item.className = 'evidence-paper-item';
                
                let chunksHTML = '';
                if (p.evidence_chunks && p.evidence_chunks.length > 0) {
                    chunksHTML = `<ul class="evidence-chunks-list">` + 
                        p.evidence_chunks.map(chunk => `<li class="evidence-chunk">"${escapeHTML(chunk)}"</li>`).join('') +
                        `</ul>`;
                } else {
                    chunksHTML = '<p class="text-secondary" style="font-size: 0.85rem; font-style: italic;">No specific text excerpt mapped.</p>';
                }
                
                item.innerHTML = `
                    <h5>${escapeHTML(p.title)}</h5>
                    ${chunksHTML}
                `;
                list.appendChild(item);
            });
        } else {
            list.innerHTML = '<div class="empty-list">No supporting evidence compiled.</div>';
        }
    } catch (err) {
        title.textContent = 'Error Loading Details';
        list.innerHTML = `<div class="empty-list text-error">Failed to fetch gap evidence: ${err.message}</div>`;
    }
}

// ==========================================
// METHODOLOGY COMPARISON MODAL
// ==========================================
async function viewDetailedComparison() {
    openModal('modal-comparison');
    
    const methDiv = document.getElementById('v-methodology-content');
    const limDiv = document.getElementById('v-limitations-content');
    const futDiv = document.getElementById('v-futurework-content');
    
    methDiv.innerHTML = '<div class="spinner" style="width: 25px; height: 25px; margin: 2rem auto;"></div>';
    limDiv.innerHTML = '';
    futDiv.innerHTML = '';
    
    try {
        const comparison = await apiCall(`/projects/${state.activeProjectId}/comparison`);
        state.activeComparison = comparison;
        
        methDiv.textContent = comparison.methodology_comparison || 'No methodology comparison data compiled.';
        limDiv.textContent = comparison.limitation_comparison || 'No limitation comparison data compiled.';
        futDiv.textContent = comparison.future_work_comparison || 'No future opportunities compiled.';
    } catch (err) {
        methDiv.innerHTML = `<p class="empty-list text-error">No methodology comparison data generated yet. Click "Generate Comparison" in the dashboard. (Error: ${err.message})</p>`;
        limDiv.innerHTML = '<p class="empty-list">Not available.</p>';
        futDiv.innerHTML = '<p class="empty-list">Not available.</p>';
    }
}

function switchVerticalTab(evt, tabId) {
    const tabPanes = document.querySelectorAll('.v-tab-pane');
    tabPanes.forEach(pane => pane.classList.remove('active'));
    
    const tabBtns = document.querySelectorAll('.v-tab-btn');
    tabBtns.forEach(btn => btn.classList.remove('active'));
    
    document.getElementById(tabId).classList.add('active');
    evt.currentTarget.classList.add('active');
}

// ==========================================
// SCREEN 1.5: INTERMEDIATE UPLOAD FLOW
// ==========================================
async function loadProjectUploadFlowData() {
    const project = await apiCall(`/projects/${state.activeProjectId}`);
    state.activeProject = project;
    
    document.getElementById('upload-project-title').textContent = project.title;
    document.getElementById('upload-project-description').textContent = project.description || 'No description provided.';
    
    document.getElementById('upload-flow-progress-list').style.display = 'none';
    document.getElementById('upload-flow-status-items').innerHTML = '';

    const batches = await apiCall(`/papers/${state.activeProjectId}/batches`);
    let targetBatch = null;
    
    if (batches.length === 0) {
        targetBatch = await apiCall('/batches', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
                project_id: state.activeProjectId,
                batch_name: 'Default Batch'
            })
        });
    } else {
        targetBatch = batches[0];
    }
    
    state.activeBatchId = targetBatch.batch_id;
    state.activeBatch = targetBatch;

    setupUploadFlowDragAndDrop();
    await refreshUploadFlowPapers();
}

function setupUploadFlowDragAndDrop() {
    const zone = document.getElementById('upload-flow-zone');
    if (!zone) return;
    
    ['dragenter', 'dragover', 'dragleave', 'drop'].forEach(eventName => {
        zone.addEventListener(eventName, preventDefaults, false);
    });
    
    function preventDefaults(e) {
        e.preventDefault();
        e.stopPropagation();
    }
    
    ['dragenter', 'dragover'].forEach(eventName => {
        zone.addEventListener(eventName, () => zone.classList.add('dragover'), false);
    });
    
    ['dragleave', 'drop'].forEach(eventName => {
        zone.addEventListener(eventName, () => zone.classList.remove('dragover'), false);
    });
    
    zone.addEventListener('drop', (e) => {
        const dt = e.dataTransfer;
        const files = dt.files;
        handleUploadFlowFiles(files);
    }, false);
}

async function handleUploadFlowFiles(files) {
    if (!files || files.length === 0) return;
    
    const progressList = document.getElementById('upload-flow-progress-list');
    const statusItems = document.getElementById('upload-flow-status-items');
    progressList.style.display = 'block';

    for (const file of files) {
        if (!file.name.toLowerCase().endsWith('.pdf')) {
            showToast(`Skipped "${file.name}": Only PDF files are supported.`, 'error');
            continue;
        }

        const itemDiv = document.createElement('div');
        itemDiv.className = 'upload-progress-item';
        itemDiv.innerHTML = `
            <span class="upload-progress-name">${escapeHTML(file.name)}</span>
            <span class="upload-progress-status uploading">Uploading...</span>
        `;
        statusItems.appendChild(itemDiv);
        
        const statusSpan = itemDiv.querySelector('.upload-progress-status');

        try {
            const formData = new FormData();
            formData.append('uploaded_file', file);
            
            await apiCall(`/papers/upload/${state.activeBatchId}`, {
                method: 'POST',
                body: formData
            });

            statusSpan.className = 'upload-progress-status success';
            statusSpan.textContent = 'Success';
            showToast(`Uploaded "${file.name}"!`);
        } catch (err) {
            statusSpan.className = 'upload-progress-status error';
            statusSpan.textContent = 'Failed';
            showToast(`Failed to upload "${file.name}": ${err.message}`, 'error');
        }
    }

    await refreshUploadFlowPapers();
}

async function refreshUploadFlowPapers() {
    const list = document.getElementById('upload-flow-papers-list');
    const title = document.getElementById('upload-flow-papers-title');
    if (!list) return;
    
    try {
        const papers = await apiCall(`/batches/${state.activeBatchId}/papers`);
        title.textContent = `Uploaded Papers (${papers.length})`;
        
        if (papers.length === 0) {
            list.innerHTML = '<div class="empty-list" style="padding: 1rem;">No papers uploaded yet.</div>';
            return;
        }

        list.innerHTML = '';
        papers.forEach((p, idx) => {
            const card = document.createElement('div');
            card.className = 'paper-card';
            card.innerHTML = `
                <div class="paper-card-left">
                    <span class="paper-index" style="color: var(--text-muted); font-weight: bold; margin-right: 0.5rem;">${idx + 1}.</span>
                    <div class="paper-icon"><i data-lucide="file-text"></i></div>
                    <div>
                        <div class="paper-title">${escapeHTML(p.title)}</div>
                        <div class="paper-author">Paper ID: ${p.paper_id}</div>
                    </div>
                </div>
            `;

            // Create delete button dynamically and bind real event listener
            const deleteBtn = document.createElement('button');
            deleteBtn.className = 'delete-card-btn';
            deleteBtn.title = 'Delete Paper';
            deleteBtn.innerHTML = '<i data-lucide="trash-2"></i>';
            deleteBtn.addEventListener('click', (e) => {
                e.stopPropagation();
                confirmDeletePaper(p.paper_id, p.title, 'upload-flow');
            });
            card.appendChild(deleteBtn);

            list.appendChild(card);
        });
        lucide.createIcons();
    } catch (err) {
        list.innerHTML = `<div class="empty-list">Error loading papers: ${err.message}</div>`;
    }
}

function skipToDashboard() {
    navigateTo('project', { projectId: state.activeProjectId });
}

async function analyzeAndGoToDashboard() {
    const btn = document.getElementById('btn-analyze-upload-flow');
    btn.disabled = true;
    btn.innerHTML = '<div class="spinner" style="width: 16px; height: 16px; border-width: 2px; margin: 0;"></div>&nbsp;<span>Analyzing...</span>';
    showToast('Analyzing uploaded papers. Running literature extractor agents...', 'info');
    
    try {
        const result = await apiCall(`/batches/${state.activeBatchId}/analyze`, { method: 'POST' });
        showToast(`Analysis complete! Analyzed ${result.analyzed_count} papers.`);
        
        try {
            await apiCall(`/projects/${state.activeProjectId}/generate-gaps`, { method: 'POST' });
            await apiCall(`/projects/${state.activeProjectId}/compare`, { method: 'POST' });
        } catch (_) {}

        navigateTo('project', { projectId: state.activeProjectId });
    } catch (err) {
        showToast(`Analysis failed: ${err.message}`, 'error');
    } finally {
        btn.disabled = false;
        btn.innerHTML = '<i data-lucide="cpu"></i><span>Analyze & View Dashboard</span>';
        lucide.createIcons();
    }
}

// Utility Helpers
function escapeHTML(str) {
    if (!str) return '';
    return str.replace(/[&<>'"]/g, 
        tag => ({
            '&': '&amp;',
            '<': '&lt;',
            '>': '&gt;',
            "'": '&#39;',
            '"': '&quot;'
        }[tag] || tag)
    );
}

// ==========================================
// DELETE HANDLERS
// ==========================================
async function confirmDeleteProject(projectId, projectTitle) {
    if (confirm(`Are you sure you want to delete the project "${projectTitle}"?\nThis will permanently remove all of its batches, papers, and analysis data.`)) {
        try {
            await apiCall(`/projects/${projectId}`, { method: 'DELETE' });
            showToast(`Project "${projectTitle}" deleted successfully.`);
            navigateTo('home');
        } catch (err) {
            showToast(`Failed to delete project: ${err.message}`, 'error');
        }
    }
}

async function confirmDeleteBatch(batchId, batchName) {
    if (confirm(`Are you sure you want to delete the batch "${batchName}"?\nThis will permanently remove all papers in this batch.`)) {
        try {
            await apiCall(`/batches/${batchId}`, { method: 'DELETE' });
            showToast(`Batch "${batchName}" deleted successfully.`);
            await loadBatchesData();
            await refreshProjectStats();
        } catch (err) {
            showToast(`Failed to delete batch: ${err.message}`, 'error');
        }
    }
}

async function confirmDeletePaper(paperId, paperTitle, context) {
    if (confirm(`Are you sure you want to delete the paper "${paperTitle}"?`)) {
        try {
            await apiCall(`/papers/${paperId}`, { method: 'DELETE' });
            showToast(`Paper "${paperTitle}" deleted successfully.`);
            if (context === 'papers') {
                await loadPapersData();
            } else if (context === 'upload-flow') {
                await refreshUploadFlowPapers();
            }
            await refreshProjectStats();
        } catch (err) {
            showToast(`Failed to delete paper: ${err.message}`, 'error');
        }
    }
}
