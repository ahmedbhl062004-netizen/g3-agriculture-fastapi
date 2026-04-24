// G3 Agriculture Admin JavaScript - Integrated with API
// API Configuration
const API_BASE_URL = 'http://127.0.0.1:8006';

// Global variables
let enqueteurs = [];
let recensements = [];
let cultures = [];
let arbres = [];
let superficies = [];
let typeCultures = [];
let typeArbres = [];
let typeSuperficies = [];
let farmers = JSON.parse(localStorage.getItem('farmers')) || [];
let drafts = JSON.parse(localStorage.getItem('drafts')) || [];
let notifications = [];
let _currentPage = 'dashboard';

// ===== شاشة الافتتاحية =====
window.addEventListener('load', function () {
    let progress = 0;
    let splashProgress = document.getElementById('splashProgress');
    let splashText = document.getElementById('splashText');
    let splashScreen = document.getElementById('splashScreen');

    let interval = setInterval(function () {
        progress += Math.random() * 30;
        if (progress >= 100) {
            progress = 100;
            if (splashProgress) splashProgress.style.width = progress + '%';
            if (splashText) splashText.textContent = 'تم التحميل بنجاح';

            setTimeout(function () {
                if (splashScreen) {
                    splashScreen.classList.add('fade-out');
                    setTimeout(function () {
                        splashScreen.style.display = 'none';
                    }, 1500);
                }
            }, 500);

            clearInterval(interval);
        } else {
            if (splashProgress) splashProgress.style.width = progress + '%';
            if (splashText) splashText.textContent = 'جاري التحميل... ' + Math.floor(progress) + '%';
        }
    }, 200);

    // تهيئة التطبيق
    initializeApp();
});

// Initialize application
async function initializeApp() {
    try {
        // Initialize sample data
        await initializeSampleData();
        
        // Load all data
        await loadAllData();
        
        // Setup form handlers
        setupFormHandlers();
        
        // Initialize farmers data
        initializeFarmersData();
        
        // Update dashboard
        updateDashboard();
        
        // Add initial notifications
        addNotification('مرحباً بك في نظام G3 Agriculture');
        addNotification('تم تحديث النظام بنجاح');
        
        console.log('G3 Admin initialized successfully');
    } catch (error) {
        console.error('Error initializing app:', error);
        showAlert('خطأ في تهيئة التطبيق', 'danger');
    }
}

// Initialize sample data
async function initializeSampleData() {
    try {
        const response = await fetch(`${API_BASE_URL}/init-data`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            }
        });
        
        if (!response.ok) {
            console.log('Sample data already initialized or failed to initialize');
        }
    } catch (error) {
        console.log('Sample data initialization failed:', error);
    }
}

// Load all data
async function loadAllData() {
    await Promise.all([
        loadEnqueteurs(),
        loadRecensements(),
        loadTypeCultures(),
        loadTypeArbres(),
        loadTypeSuperficies()
    ]);
}

// Initialize farmers data
function initializeFarmersData() {
    if (farmers.length === 0) {
        farmers = [
            {
                id: 1,
                name: "علي بن محمد",
                phone: "0550123456",
                wilaya: "16",
                wilayaName: "الجزائر",
                area: 15.5,
                birthYear: 1985,
                sexe: "male",
                education: "جامعي",
                formation: "مهندس",
                adresse: "حي الرياض, الجزائر العاصمة",
                bovins: 12,
                ovins: 45,
                caprins: 8,
                equins: 2,
                pouletsChair: 500,
                ruchesModernes: 15,
                superficieSeche: 10,
                superficieIrriguee: 5.5,
                date: "2025-01-15T10:30:00.000Z",
                status: "active"
            },
            {
                id: 2,
                name: "فاطمة الزهراء",
                phone: "0555123789",
                wilaya: "31",
                wilayaName: "وهران",
                area: 8.2,
                birthYear: 1990,
                sexe: "female",
                education: "ثانوي",
                formation: "تقني",
                adresse: "حي السلام, وهران",
                bovins: 5,
                ovins: 20,
                caprins: 12,
                pouletsPondeuses: 200,
                superficieSeche: 3,
                superficieIrriguee: 5.2,
                date: "2025-02-20T14:45:00.000Z",
                status: "active"
            }
        ];
        localStorage.setItem('farmers', JSON.stringify(farmers));
    }
}

// Setup form handlers
function setupFormHandlers() {
    // Enquêteur form
    const enqueteurForm = document.getElementById('enqueteurForm');
    if (enqueteurForm) {
        enqueteurForm.addEventListener('submit', async function(e) {
            e.preventDefault();
            await createEnqueteur();
        });
    }
    
    // Recensement form
    const recensementForm = document.getElementById('recensementForm');
    if (recensementForm) {
        recensementForm.addEventListener('submit', async function(e) {
            e.preventDefault();
            await createRecensement();
        });
    }
    
    // Culture form
    const cultureForm = document.getElementById('cultureForm');
    if (cultureForm) {
        cultureForm.addEventListener('submit', async function(e) {
            e.preventDefault();
            await createCulture();
        });
    }
    
    // Arbre form
    const arbreForm = document.getElementById('arbreForm');
    if (arbreForm) {
        arbreForm.addEventListener('submit', async function(e) {
            e.preventDefault();
            await createArbre();
        });
    }
    
    // Superficie form
    const superficieForm = document.getElementById('superficieForm');
    if (superficieForm) {
        superficieForm.addEventListener('submit', async function(e) {
            e.preventDefault();
            await createSuperficie();
        });
    }

    // Farmer form (survey)
    const farmerForm = document.getElementById('farmerForm');
    if (farmerForm) {
        farmerForm.addEventListener('submit', function(e) {
            e.preventDefault();
            saveFarmer();
        });
    }
}

// Update dashboard
function updateDashboard() {
    // Update counts
    document.querySelectorAll('#sidebarFarmerCount, #farmerCount, #dashboardFarmerCount').forEach(el => {
        if (el) el.textContent = farmers.length;
    });

    // Calculate statistics
    let totalArea = farmers.reduce((sum, f) => sum + (parseFloat(f.area) || 0), 0);
    let totalBovins = farmers.reduce((sum, f) => sum + (parseInt(f.bovins) || 0), 0);
    let totalOvins = farmers.reduce((sum, f) => sum + (parseInt(f.ovins) || 0), 0);
    let totalCaprins = farmers.reduce((sum, f) => sum + (parseInt(f.caprins) || 0), 0);
    let totalAnimals = totalBovins + totalOvins + totalCaprins;

    // Update display elements
    document.querySelectorAll('#totalArea').forEach(el => {
        if (el) el.textContent = totalArea.toFixed(1);
    });

    document.querySelectorAll('#totalAnimals').forEach(el => {
        if (el) el.textContent = totalAnimals;
    });

    document.querySelectorAll('#sidebarAreaCount').forEach(el => {
        if (el) el.textContent = totalArea.toFixed(1);
    });

    // Update charts
    updateCharts();
}

// ===== API Functions =====

// Load Enquêteurs
async function loadEnqueteurs() {
    try {
        const response = await fetch(`${API_BASE_URL}/enqueteurs`);
        if (response.ok) {
            enqueteurs = await response.json();
            updateEnqueteurSelects();
        }
    } catch (error) {
        console.error('Error loading enqueteurs:', error);
    }
}

// Create Enquêteur
async function createEnqueteur() {
    const formData = {
        nom: document.getElementById('enqueteurNom')?.value,
        prenom: document.getElementById('enqueteurPrenom')?.value,
        email: document.getElementById('enqueteurEmail')?.value,
        telephone: document.getElementById('enqueteurTelephone')?.value,
        region: document.getElementById('enqueteurRegion')?.value
    };
    
    try {
        const response = await fetch(`${API_BASE_URL}/enqueteurs`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(formData)
        });
        
        if (response.ok) {
            const newEnqueteur = await response.json();
            enqueteurs.push(newEnqueteur);
            updateEnqueteurSelects();
            
            // Reset form
            document.getElementById('enqueteurForm')?.reset();
            
            showAlert('تم إضافة المحقق بنجاح', 'success');
            addNotification(`تم إضافة محقق جديد: ${newEnqueteur.nom} ${newEnqueteur.prenom}`);
        } else {
            const error = await response.json();
            throw new Error(error.detail || 'Failed to create enqueteur');
        }
    } catch (error) {
        console.error('Error creating enqueteur:', error);
        showAlert('خطأ في إضافة المحقق: ' + error.message, 'danger');
    }
}

// Load Recensements
async function loadRecensements() {
    try {
        const response = await fetch(`${API_BASE_URL}/recensements`);
        if (response.ok) {
            recensements = await response.json();
            updateRecensementSelects();
        }
    } catch (error) {
        console.error('Error loading recensements:', error);
    }
}

// Create Recensement
async function createRecensement() {
    const formData = {
        campagne_agricole: document.getElementById('recensementCampagne')?.value,
        id_enqueteur: document.getElementById('recensementEnqueteur')?.value,
        statut: document.getElementById('recensementStatut')?.value,
        observations: document.getElementById('recensementObservations')?.value
    };
    
    try {
        const response = await fetch(`${API_BASE_URL}/recensements`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(formData)
        });
        
        if (response.ok) {
            const newRecensement = await response.json();
            recensements.push(newRecensement);
            updateRecensementSelects();
            
            // Reset form
            document.getElementById('recensementForm')?.reset();
            
            showAlert('تم إضافة الإحصاء بنجاح', 'success');
            addNotification(`تم إضافة إحصاء جديد: ${newRecensement.campagne_agricole}`);
        } else {
            const error = await response.json();
            throw new Error(error.detail || 'Failed to create recensement');
        }
    } catch (error) {
        console.error('Error creating recensement:', error);
        showAlert('خطأ في إضافة الإحصاء: ' + error.message, 'danger');
    }
}

// Load Type Cultures
async function loadTypeCultures() {
    try {
        const response = await fetch(`${API_BASE_URL}/type-cultures`);
        if (response.ok) {
            typeCultures = await response.json();
            updateTypeCultureSelects();
        }
    } catch (error) {
        console.error('Error loading type cultures:', error);
    }
}

// Load Type Arbres
async function loadTypeArbres() {
    try {
        const response = await fetch(`${API_BASE_URL}/type-arbres`);
        if (response.ok) {
            typeArbres = await response.json();
            updateTypeArbreSelects();
        }
    } catch (error) {
        console.error('Error loading type arbres:', error);
    }
}

// Load Type Superficies
async function loadTypeSuperficies() {
    try {
        const response = await fetch(`${API_BASE_URL}/type-superficies`);
        if (response.ok) {
            typeSuperficies = await response.json();
            updateTypeSuperficieSelects();
        }
    } catch (error) {
        console.error('Error loading type superficies:', error);
    }
}

// Create Culture
async function createCulture() {
    const formData = {
        recensement_id: document.getElementById('cultureRecensement')?.value,
        type_culture_id: parseInt(document.getElementById('cultureType')?.value),
        surface_sec: parseFloat(document.getElementById('cultureSurfaceSec')?.value) || null,
        surface_irrigue: parseFloat(document.getElementById('cultureSurfaceIrrigue')?.value) || null
    };
    
    try {
        const response = await fetch(`${API_BASE_URL}/cultures`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(formData)
        });
        
        if (response.ok) {
            const newCulture = await response.json();
            cultures.push(newCulture);
            
            // Reset form
            document.getElementById('cultureForm')?.reset();
            
            showAlert('تم إضافة المحصول بنجاح', 'success');
            addNotification(`تم إضافة محصول جديد`);
        } else {
            const error = await response.json();
            throw new Error(error.detail || 'Failed to create culture');
        }
    } catch (error) {
        console.error('Error creating culture:', error);
        showAlert('خطأ في إضافة المحصول: ' + error.message, 'danger');
    }
}

// Create Arbre
async function createArbre() {
    const formData = {
        recensement_id: document.getElementById('arbreRecensement')?.value,
        type_arbre_id: parseInt(document.getElementById('arbreType')?.value),
        nombre: parseInt(document.getElementById('arbreNombre')?.value)
    };
    
    try {
        const response = await fetch(`${API_BASE_URL}/arbres`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(formData)
        });
        
        if (response.ok) {
            const newArbre = await response.json();
            arbres.push(newArbre);
            
            // Reset form
            document.getElementById('arbreForm')?.reset();
            
            showAlert('تم إضافة الأشجار بنجاح', 'success');
            addNotification(`تم إضافة ${newArbre.nombre} شجرة`);
        } else {
            const error = await response.json();
            throw new Error(error.detail || 'Failed to create arbre');
        }
    } catch (error) {
        console.error('Error creating arbre:', error);
        showAlert('خطأ في إضافة الأشجار: ' + error.message, 'danger');
    }
}

// Create Superficie
async function createSuperficie() {
    const formData = {
        recensement_id: document.getElementById('superficieRecensement')?.value,
        type_superficie_id: parseInt(document.getElementById('superficieType')?.value),
        surface_sec: parseFloat(document.getElementById('superficieSurfaceSec')?.value) || null,
        surface_irrigue: parseFloat(document.getElementById('superficieSurfaceIrrigue')?.value) || null
    };
    
    try {
        const response = await fetch(`${API_BASE_URL}/superficies`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(formData)
        });
        
        if (response.ok) {
            const newSuperficie = await response.json();
            superficies.push(newSuperficie);
            
            // Reset form
            document.getElementById('superficieForm')?.reset();
            
            showAlert('تم إضافة المساحة بنجاح', 'success');
            addNotification(`تم إضافة مساحة جديدة`);
        } else {
            const error = await response.json();
            throw new Error(error.detail || 'Failed to create superficie');
        }
    } catch (error) {
        console.error('Error creating superficie:', error);
        showAlert('خطأ في إضافة المساحة: ' + error.message, 'danger');
    }
}

// Update select elements
function updateEnqueteurSelects() {
    const selects = ['recensementEnqueteur'];
    selects.forEach(selectId => {
        const select = document.getElementById(selectId);
        if (select) {
            select.innerHTML = '<option value="">اختر المحقق</option>';
            enqueteurs.forEach(enqueteur => {
                const option = `<option value="${enqueteur.id_enqueteur}">${enqueteur.nom} ${enqueteur.prenom}</option>`;
                select.innerHTML += option;
            });
        }
    });
}

function updateRecensementSelects() {
    const selects = ['cultureRecensement', 'arbreRecensement', 'superficieRecensement'];
    selects.forEach(selectId => {
        const select = document.getElementById(selectId);
        if (select) {
            select.innerHTML = '<option value="">اختر الإحصاء</option>';
            recensements.forEach(recensement => {
                const option = `<option value="${recensement.id_recensement}">${recensement.campagne_agricole} - ${new Date(recensement.date_recensement).toLocaleDateString('ar-DZ')}</option>`;
                select.innerHTML += option;
            });
        }
    });
}

function updateTypeCultureSelects() {
    const select = document.getElementById('cultureType');
    if (select) {
        select.innerHTML = '<option value="">اختر النوع</option>';
        typeCultures.forEach(type => {
            const option = `<option value="${type.id}">${type.nom_fr}</option>`;
            select.innerHTML += option;
        });
    }
}

function updateTypeArbreSelects() {
    const select = document.getElementById('arbreType');
    if (select) {
        select.innerHTML = '<option value="">اختر النوع</option>';
        typeArbres.forEach(type => {
            const option = `<option value="${type.id}">${type.nom_fr}</option>`;
            select.innerHTML += option;
        });
    }
}

function updateTypeSuperficieSelects() {
    const select = document.getElementById('superficieType');
    if (select) {
        select.innerHTML = '<option value="">اختر النوع</option>';
        typeSuperficies.forEach(type => {
            const option = `<option value="${type.id}">${type.nom_fr}</option>`;
            select.innerHTML += option;
        });
    }
}

// ===== Farmers Management =====

// Save farmer
function saveFarmer() {
    let name = document.getElementById('farmerName')?.value;
    if (!name) {
        showAlert('الاسم مطلوب', 'warning');
        return;
    }

    let farmer = {
        id: Date.now(),
        name: name,
        phone: document.getElementById('farmerPhone')?.value || '',
        wilaya: document.getElementById('farmerWilaya')?.value || '',
        area: parseFloat(document.getElementById('farmerArea')?.value) || 0,
        birthYear: parseInt(document.getElementById('farmerBirthYear')?.value) || 1980,
        sexe: document.querySelector('input[name="farmerSexe"]:checked')?.value || 'male',
        bovins: parseInt(document.getElementById('farmerBovins')?.value) || 0,
        ovins: parseInt(document.getElementById('farmerOvins')?.value) || 0,
        caprins: parseInt(document.getElementById('farmerCaprins')?.value) || 0,
        date: new Date().toISOString(),
        status: 'pending'
    };

    farmers.push(farmer);
    localStorage.setItem('farmers', JSON.stringify(farmers));

    addNotification(`تم إضافة فلاح جديد: ${farmer.name}`);
    updateDashboard();

    // Reset form
    document.getElementById('farmerForm')?.reset();

    // Show success message
    showAlert('تم حفظ بيانات الفلاح بنجاح', 'success');
}

// Render farmers list
function renderFarmersList() {
    let container = document.getElementById('farmersList');
    if (!container) return;

    if (farmers.length === 0) {
        container.innerHTML = '<p style="text-align:center;padding:40px;color:var(--primary)">لا يوجد فلاحون حالياً</p>';
        return;
    }

    container.innerHTML = farmers.map(f => {
        let totalAnimals = (parseInt(f.bovins) || 0) + (parseInt(f.ovins) || 0) + (parseInt(f.caprins) || 0);
        let statusClass = f.status === 'active' ? 'approved' : f.status === 'rejected' ? 'rejected' : 'pending';
        let statusText = f.status === 'active' ? 'نشط' : f.status === 'rejected' ? 'مرفوض' : 'في الانتظار';

        return `
            <div class="farmer-card" data-id="${f.id}">
                <div class="farmer-header">
                    <div class="farmer-avatar">
                        <i class="fas fa-${f.sexe === 'female' ? 'user-circle' : 'user-tie'}"></i>
                    </div>
                    <div class="farmer-info">
                        <h4>${f.name}</h4>
                        <p><i class="fas fa-map-marker-alt"></i> ${f.wilayaName || f.wilaya || 'غير محدد'}</p>
                    </div>
                </div>
                <div class="farmer-stats">
                    <div class="farmer-stat">
                        <i class="fas fa-tractor"></i>
                        <span>${f.area || '0'}</span>
                        <small>هكتار</small>
                    </div>
                    <div class="farmer-stat">
                        <i class="fas fa-paw"></i>
                        <span>${totalAnimals}</span>
                        <small>رأس</small>
                    </div>
                    <div class="farmer-stat">
                        <i class="fas fa-phone"></i>
                        <span>${f.phone || 'غير محدد'}</span>
                        <small>هاتف</small>
                    </div>
                </div>
                <div class="farmer-footer">
                    <span class="farmer-status ${statusClass}">${statusText}</span>
                    <div class="farmer-actions">
                        <button class="btn btn-view" onclick="viewFileDetails(${f.id})">
                            <i class="fas fa-eye"></i> عرض التفاصيل
                        </button>
                    </div>
                </div>
            </div>
        `;
    }).join('');
}

// ===== Navigation =====

// Show page
function showPage(page) {
    _currentPage = page;
    
    // Update active menu
    document.querySelectorAll('.menu-item').forEach(el => {
        el.classList.remove('active');
    });
    document.querySelectorAll(`[onclick="showPage('${page}')"]`).forEach(el => {
        el.classList.add('active');
    });

    // Update page title
    const titles = {
        'dashboard': { title: 'لوحة التحكم', subtitle: 'نظرة عامة على النظام' },
        'survey': { title: 'استبيان جديد', subtitle: 'إضافة بيانات فلاح جديد' },
        'farmers': { title: 'الفلاحون', subtitle: 'قائمة جميع الفلاحين' },
        'reports': { title: 'التقارير', subtitle: 'تقارير وإحصائيات مفصلة' },
        'statistics': { title: 'الإحصائيات', subtitle: 'إحصائيات مفصلة' },
        'maps': { title: 'الخرائط', subtitle: 'عرض الخرائط الجغرافية' },
        'enqueteurs': { title: 'المحققون', subtitle: 'إدارة المحققين' },
        'recensements': { title: 'الإحصاءات', subtitle: 'إدارة الإحصاءات' }
    };

    const pageInfo = titles[page] || titles['dashboard'];
    document.getElementById('pageTitle').textContent = pageInfo.title;
    document.getElementById('pageSubtitle').textContent = pageInfo.subtitle;

    // Load content
    let content = document.getElementById('mainContent');

    switch (page) {
        case 'dashboard':
            content.innerHTML = getDashboardHTML();
            setTimeout(() => {
                updateDashboard();
                updateCharts();
            }, 100);
            break;
        case 'survey':
            content.innerHTML = getSurveyHTML();
            break;
        case 'farmers':
            content.innerHTML = getFarmersHTML();
            setTimeout(renderFarmersList, 100);
            break;
        case 'enqueteurs':
            content.innerHTML = getEnqueteursHTML();
            setTimeout(displayEnqueteurs, 100);
            break;
        case 'recensements':
            content.innerHTML = getRecensementsHTML();
            setTimeout(displayRecensements, 100);
            break;
        case 'reports':
            content.innerHTML = getReportsHTML();
            setTimeout(() => {
                updateDashboard();
                updateCharts();
            }, 100);
            break;
        case 'statistics':
            content.innerHTML = getStatisticsHTML();
            setTimeout(updateDashboard, 100);
            break;
        case 'maps':
            content.innerHTML = getMapsHTML();
            break;
    }
}

// ===== HTML Templates =====

function getDashboardHTML() {
    let totalArea = farmers.reduce((sum, f) => sum + (parseFloat(f.area) || 0), 0);
    let totalAnimals = farmers.reduce((sum, f) => sum + (parseInt(f.bovins) || 0) + (parseInt(f.ovins) || 0) + (parseInt(f.caprins) || 0), 0);
    let activeFarmers = farmers.filter(f => f.status === 'active').length;
    let activePercentage = farmers.length ? Math.round((activeFarmers / farmers.length) * 100) : 0;

    return `
        <div class="stats-grid">
            <div class="stat-card">
                <div class="stat-header">
                    <div class="stat-icon"><i class="fas fa-users"></i></div>
                    <div class="stat-change positive">+${farmers.length > 0 ? Math.round(farmers.filter(f => new Date(f.date) > new Date(Date.now() - 30 * 24 * 60 * 60 * 1000)).length / farmers.length * 100) : 0}%</div>
                </div>
                <div class="stat-value" id="dashboardFarmerCount">${farmers.length}</div>
                <div class="stat-label">الفلاحون</div>
            </div>

            <div class="stat-card">
                <div class="stat-header">
                    <div class="stat-icon"><i class="fas fa-tractor"></i></div>
                    <div class="stat-change positive">+15%</div>
                </div>
                <div class="stat-value" id="totalArea">${totalArea.toFixed(1)}</div>
                <div class="stat-label">المساحة (هكتار)</div>
            </div>

            <div class="stat-card">
                <div class="stat-header">
                    <div class="stat-icon"><i class="fas fa-paw"></i></div>
                    <div class="stat-change positive">+8%</div>
                </div>
                <div class="stat-value" id="totalAnimals">${totalAnimals}</div>
                <div class="stat-label">الحيوانات</div>
            </div>

            <div class="stat-card">
                <div class="stat-header">
                    <div class="stat-icon"><i class="fas fa-check-circle"></i></div>
                    <div class="stat-change positive">+12%</div>
                </div>
                <div class="stat-value" id="activePercentage">${activePercentage}%</div>
                <div class="stat-label">النسبة النشطة</div>
            </div>
        </div>

        <div class="charts-grid">
            <div class="chart-card">
                <div class="chart-header">
                    <h3>التسجيلات الشهرية</h3>
                </div>
                <div class="chart-container">
                    <canvas id="registrationsChart"></canvas>
                </div>
            </div>

            <div class="chart-card">
                <div class="chart-header">
                    <h3>توزيع المحاصيل</h3>
                </div>
                <div class="chart-container">
                    <canvas id="cropsChart"></canvas>
                </div>
            </div>
        </div>

        <div class="recent-activity" style="background: rgba(255,255,255,0.8); border-radius: 25px; padding: 20px; margin-top: 20px;">
            <h3 style="color: var(--primary-dark); margin-bottom: 20px;">الفلاحون الأخيرون</h3>
            <div style="display: grid; gap: 15px;">
                ${farmers.slice(-3).reverse().map(f => `
                    <div style="display: flex; justify-content: space-between; align-items: center; padding: 15px; background: rgba(255,255,255,0.5); border-radius: 15px;">
                        <div>
                            <strong style="color: var(--primary-dark);">${f.name}</strong>
                            <p style="color: var(--primary); font-size: 13px;">${f.wilayaName || f.wilaya || 'غير محدد'}</p>
                        </div>
                        <span style="color: var(--secondary); font-size: 13px;">${getTimeAgo(new Date(f.date))}</span>
                    </div>
                `).join('')}
            </div>
        </div>
    `;
}

function getSurveyHTML() {
    return `
        <div class="survey-form">
            <form id="farmerForm">
                <div class="form-row">
                    <div class="form-group">
                        <label>الاسم الكامل *</label>
                        <input type="text" class="form-control" id="farmerName" placeholder="أدخل اسم الفلاح" required>
                    </div>
                    <div class="form-group">
                        <label>رقم الهاتف</label>
                        <input type="tel" class="form-control" id="farmerPhone" placeholder="05XX XX XX XX">
                    </div>
                </div>

                <div class="form-row">
                    <div class="form-group">
                        <label>الولاية</label>
                        <select class="form-select" id="farmerWilaya">
                            <option value="">اختر الولاية</option>
                            <option value="16">الجزائر</option>
                            <option value="31">وهران</option>
                            <option value="25">قسنطينة</option>
                            <option value="23">عنابة</option>
                            <option value="19">سطيف</option>
                        </select>
                    </div>
                    <div class="form-group">
                        <label>المساحة (هكتار)</label>
                        <input type="number" step="0.1" class="form-control" id="farmerArea" placeholder="المساحة الإجمالية">
                    </div>
                </div>

                <div class="form-row">
                    <div class="form-group">
                        <label>سنة الميلاد</label>
                        <input type="number" class="form-control" id="farmerBirthYear" placeholder="1990" min="1900" max="2025">
                    </div>
                    <div class="form-group">
                        <label>الجنس</label>
                        <div style="display: flex; gap: 20px; padding: 10px 0;">
                            <label><input type="radio" name="farmerSexe" value="male" checked> ذكر</label>
                            <label><input type="radio" name="farmerSexe" value="female"> أنثى</label>
                        </div>
                    </div>
                </div>

                <div class="form-row">
                    <div class="form-group">
                        <label>الأبقار</label>
                        <input type="number" class="form-control" id="farmerBovins" value="0" min="0">
                    </div>
                    <div class="form-group">
                        <label>الأغنام</label>
                        <input type="number" class="form-control" id="farmerOvins" value="0" min="0">
                    </div>
                </div>

                <div class="form-row">
                    <div class="form-group">
                        <label>الماعز</label>
                        <input type="number" class="form-control" id="farmerCaprins" value="0" min="0">
                    </div>
                    <div class="form-group">
                        <label>الدواجن</label>
                        <input type="number" class="form-control" id="farmerPoulets" value="0" min="0">
                    </div>
                </div>

                <div style="display: flex; gap: 15px; margin-top: 30px;">
                    <button type="submit" class="btn btn-primary">
                        <i class="fas fa-save"></i> حفظ البيانات
                    </button>
                    <button type="button" class="btn btn-secondary" onclick="showPage('dashboard')">
                        <i class="fas fa-times"></i> إلغاء
                    </button>
                </div>
            </form>
        </div>
    `;
}

function getFarmersHTML() {
    return `
        <div class="page-header">
            <div class="page-title">
                <h2>الفلاحون</h2>
                <p>قائمة جميع الفلاحين المسجلين</p>
            </div>
            <button class="btn btn-primary" onclick="showPage('survey')">
                <i class="fas fa-plus"></i> إضافة فلاح جديد
            </button>
        </div>

        <div id="farmersList" class="farmers-grid"></div>
    `;
}

function getEnqueteursHTML() {
    return `
        <div class="page-header">
            <div class="page-title">
                <h2>المحققون</h2>
                <p>إدارة المحققين في النظام</p>
            </div>
        </div>

        <div class="row">
            <div class="col-md-4">
                <div class="card">
                    <div class="card-header">
                        <h5><i class="fas fa-plus"></i> إضافة محقق جديد</h5>
                    </div>
                    <div class="card-body">
                        <form id="enqueteurForm">
                            <div class="mb-3">
                                <label class="form-label">الاسم *</label>
                                <input type="text" class="form-control" id="enqueteurNom" required>
                            </div>
                            <div class="mb-3">
                                <label class="form-label">اللقب *</label>
                                <input type="text" class="form-control" id="enqueteurPrenom" required>
                            </div>
                            <div class="mb-3">
                                <label class="form-label">البريد الإلكتروني *</label>
                                <input type="email" class="form-control" id="enqueteurEmail" required>
                            </div>
                            <div class="mb-3">
                                <label class="form-label">الهاتف</label>
                                <input type="tel" class="form-control" id="enqueteurTelephone">
                            </div>
                            <div class="mb-3">
                                <label class="form-label">المنطقة</label>
                                <input type="text" class="form-control" id="enqueteurRegion">
                            </div>
                            <button type="submit" class="btn btn-primary w-100">
                                <i class="fas fa-save"></i> حفظ المحقق
                            </button>
                        </form>
                    </div>
                </div>
            </div>
            <div class="col-md-8">
                <div class="card">
                    <div class="card-header d-flex justify-content-between align-items-center">
                        <h5><i class="fas fa-list"></i> قائمة المحققين</h5>
                        <button class="btn btn-sm btn-outline-primary" onclick="loadEnqueteurs()">
                            <i class="fas fa-refresh"></i> تحديث
                        </button>
                    </div>
                    <div class="card-body">
                        <div class="table-responsive">
                            <table class="table table-hover" id="enqueteursTable">
                                <thead>
                                    <tr>
                                        <th>الاسم</th>
                                        <th>اللقب</th>
                                        <th>البريد الإلكتروني</th>
                                        <th>الهاتف</th>
                                        <th>المنطقة</th>
                                        <th>الحالة</th>
                                    </tr>
                                </thead>
                                <tbody id="enqueteursTableBody">
                                    <!-- Data will be loaded here -->
                                </tbody>
                            </table>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    `;
}

function getRecensementsHTML() {
    return `
        <div class="page-header">
            <div class="page-title">
                <h2>الإحصاءات</h2>
                <p>إدارة الإحصاءات الزراعية</p>
            </div>
        </div>

        <div class="row">
            <div class="col-md-4">
                <div class="card">
                    <div class="card-header">
                        <h5><i class="fas fa-plus"></i> إحصاء جديد</h5>
                    </div>
                    <div class="card-body">
                        <form id="recensementForm">
                            <div class="mb-3">
                                <label class="form-label">الحملة الزراعية *</label>
                                <input type="text" class="form-control" id="recensementCampagne" required>
                            </div>
                            <div class="mb-3">
                                <label class="form-label">المحقق *</label>
                                <select class="form-select" id="recensementEnqueteur" required>
                                    <option value="">اختر المحقق</option>
                                </select>
                            </div>
                            <div class="mb-3">
                                <label class="form-label">الحالة</label>
                                <select class="form-select" id="recensementStatut">
                                    <option value="en_cours">قيد التنفيذ</option>
                                    <option value="termine">منتهي</option>
                                    <option value="annule">ملغي</option>
                                </select>
                            </div>
                            <div class="mb-3">
                                <label class="form-label">ملاحظات</label>
                                <textarea class="form-control" id="recensementObservations" rows="3"></textarea>
                            </div>
                            <button type="submit" class="btn btn-primary w-100">
                                <i class="fas fa-save"></i> حفظ الإحصاء
                            </button>
                        </form>
                    </div>
                </div>
            </div>
            <div class="col-md-8">
                <div class="card">
                    <div class="card-header d-flex justify-content-between align-items-center">
                        <h5><i class="fas fa-list"></i> قائمة الإحصاءات</h5>
                        <button class="btn btn-sm btn-outline-primary" onclick="loadRecensements()">
                            <i class="fas fa-refresh"></i> تحديث
                        </button>
                    </div>
                    <div class="card-body">
                        <div class="table-responsive">
                            <table class="table table-hover" id="recensementsTable">
                                <thead>
                                    <tr>
                                        <th>الحملة</th>
                                        <th>المحقق</th>
                                        <th>التاريخ</th>
                                        <th>الحالة</th>
                                    </tr>
                                </thead>
                                <tbody id="recensementsTableBody">
                                    <!-- Data will be loaded here -->
                                </tbody>
                            </table>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    `;
}

function getReportsHTML() {
    let totalArea = farmers.reduce((sum, f) => sum + (parseFloat(f.area) || 0), 0);
    let totalBovins = farmers.reduce((sum, f) => sum + (parseInt(f.bovins) || 0), 0);
    let totalOvins = farmers.reduce((sum, f) => sum + (parseInt(f.ovins) || 0), 0);
    let totalCaprins = farmers.reduce((sum, f) => sum + (parseInt(f.caprins) || 0), 0);

    return `
        <div class="page-header">
            <div class="page-title">
                <h2>التقارير</h2>
                <p>تقارير وإحصائيات مفصلة</p>
            </div>
        </div>

        <div class="stats-grid">
            <div class="stat-card">
                <div class="stat-header">
                    <div class="stat-icon"><i class="fas fa-calendar-check"></i></div>
                </div>
                <div class="stat-value">${new Date().toLocaleDateString('ar-DZ')}</div>
                <div class="stat-label">التاريخ</div>
            </div>

            <div class="stat-card">
                <div class="stat-header">
                    <div class="stat-icon"><i class="fas fa-chart-pie"></i></div>
                </div>
                <div class="stat-value">${farmers.length}</div>
                <div class="stat-label">إجمالي الفلاحين</div>
            </div>

            <div class="stat-card">
                <div class="stat-header">
                    <div class="stat-icon"><i class="fas fa-tractor"></i></div>
                </div>
                <div class="stat-value">${totalArea.toFixed(1)}</div>
                <div class="stat-label">إجمالي المساحة</div>
            </div>

            <div class="stat-card">
                <div class="stat-header">
                    <div class="stat-icon"><i class="fas fa-paw"></i></div>
                </div>
                <div class="stat-value">${totalBovins + totalOvins + totalCaprins}</div>
                <div class="stat-label">إجمالي الحيوانات</div>
            </div>
        </div>

        <div style="background: rgba(255,255,255,0.8); border-radius: 25px; padding: 30px; margin-top: 20px;">
            <h3 style="color: var(--primary-dark); margin-bottom: 20px;">إحصائيات المواشي</h3>
            <div style="display: grid; grid-template-columns: repeat(3, 1fr); gap: 20px;">
                <div style="text-align: center; padding: 20px; background: rgba(28,75,45,0.05); border-radius: 20px;">
                    <i class="fas fa-cow" style="font-size: 40px; color: var(--secondary); margin-bottom: 10px;"></i>
                    <h4 style="color: var(--primary-dark);">الأبقار</h4>
                    <p style="font-size: 24px; font-weight: 800; color: var(--primary);">${totalBovins}</p>
                </div>
                <div style="text-align: center; padding: 20px; background: rgba(28,75,45,0.05); border-radius: 20px;">
                    <i class="fas fa-sheep" style="font-size: 40px; color: var(--secondary); margin-bottom: 10px;"></i>
                    <h4 style="color: var(--primary-dark);">الأغنام</h4>
                    <p style="font-size: 24px; font-weight: 800; color: var(--primary);">${totalOvins}</p>
                </div>
                <div style="text-align: center; padding: 20px; background: rgba(28,75,45,0.05); border-radius: 20px;">
                    <i class="fas fa-goat" style="font-size: 40px; color: var(--secondary); margin-bottom: 10px;"></i>
                    <h4 style="color: var(--primary-dark);">الماعز</h4>
                    <p style="font-size: 24px; font-weight: 800; color: var(--primary);">${totalCaprins}</p>
                </div>
            </div>
        </div>
    `;
}

function getStatisticsHTML() {
    let totalArea = farmers.reduce((sum, f) => sum + (parseFloat(f.area) || 0), 0);
    let totalPoulets = farmers.reduce((sum, f) => sum + (parseInt(f.pouletsChair) || 0) + (parseInt(f.pouletsPondeuses) || 0), 0);
    let totalRuches = farmers.reduce((sum, f) => sum + (parseInt(f.ruchesModernes) || 0) + (parseInt(f.ruchesTraditionnelles) || 0), 0);
    let pendingFarmers = farmers.filter(f => f.status === 'pending').length;

    return `
        <div class="page-header">
            <div class="page-title">
                <h2>الإحصائيات</h2>
                <p>إحصائيات مفصلة</p>
            </div>
        </div>

        <div class="stats-grid">
            <div class="stat-card">
                <div class="stat-header">
                    <div class="stat-icon"><i class="fas fa-water"></i></div>
                </div>
                <div class="stat-value">${totalArea.toFixed(1)}</div>
                <div class="stat-label">المساحة المروية</div>
            </div>

            <div class="stat-card">
                <div class="stat-header">
                    <div class="stat-icon"><i class="fas fa-drumstick-bite"></i></div>
                </div>
                <div class="stat-value">${totalPoulets}</div>
                <div class="stat-label">الدواجن</div>
            </div>

            <div class="stat-card">
                <div class="stat-header">
                    <div class="stat-icon"><i class="fas fa-bug"></i></div>
                </div>
                <div class="stat-value">${totalRuches}</div>
                <div class="stat-label">خلايا النحل</div>
            </div>

            <div class="stat-card">
                <div class="stat-header">
                    <div class="stat-icon"><i class="fas fa-clock"></i></div>
                </div>
                <div class="stat-value">${pendingFarmers}</div>
                <div class="stat-label">في الانتظار</div>
            </div>
        </div>
    `;
}

function getMapsHTML() {
    return `
        <div class="page-header">
            <div class="page-title">
                <h2>الخرائط</h2>
                <p>عرض الخرائط الجغرافية</p>
            </div>
        </div>

        <div style="background: rgba(255,255,255,0.8); border-radius: 25px; padding: 50px; text-align: center;">
            <i class="fas fa-map-marked-alt" style="font-size: 80px; color: var(--secondary); margin-bottom: 20px;"></i>
            <h3 style="color: var(--primary-dark); margin-bottom: 10px;">قريباً</h3>
            <p style="color: var(--primary);">خدمة الخرائط التفاعلية قيد التطوير</p>
        </div>
    `;
}

// ===== Display Functions =====

function displayEnqueteurs() {
    const tbody = document.getElementById('enqueteursTableBody');
    if (!tbody) return;
    
    tbody.innerHTML = '';
    
    enqueteurs.forEach(enqueteur => {
        const row = `
            <tr>
                <td>${enqueteur.nom}</td>
                <td>${enqueteur.prenom}</td>
                <td>${enqueteur.email}</td>
                <td>${enqueteur.telephone || '-'}</td>
                <td>${enqueteur.region || '-'}</td>
                <td>${enqueteur.actif ? '<span class="badge bg-success">نشط</span>' : '<span class="badge bg-secondary">غير نشط</span>'}</td>
            </tr>
        `;
        tbody.innerHTML += row;
    });
}

function displayRecensements() {
    const tbody = document.getElementById('recensementsTableBody');
    if (!tbody) return;
    
    tbody.innerHTML = '';
    
    recensements.forEach(recensement => {
        const enqueteur = enqueteurs.find(e => e.id_enqueteur === recensement.id_enqueteur);
        const enqueteurName = enqueteur ? `${enqueteur.nom} ${enqueteur.prenom}` : 'غير معروف';
        
        const statusBadge = recensement.statut === 'termine' ? '<span class="badge bg-success">منتهي</span>' :
                           recensement.statut === 'annule' ? '<span class="badge bg-danger">ملغي</span>' :
                           '<span class="badge bg-warning">قيد التنفيذ</span>';
        
        const row = `
            <tr>
                <td>${recensement.campagne_agricole}</td>
                <td>${enqueteurName}</td>
                <td>${new Date(recensement.date_recensement).toLocaleDateString('ar-DZ')}</td>
                <td>${statusBadge}</td>
            </tr>
        `;
        tbody.innerHTML += row;
    });
}

// ===== Charts =====

function updateCharts() {
    if (typeof Chart === 'undefined') return;

    // Registration chart
    const registrationsCtx = document.getElementById('registrationsChart')?.getContext('2d');
    if (registrationsCtx) {
        if (window.registrationsChart) window.registrationsChart.destroy();
        
        const monthlyData = [0, 0, 0, 0, 0, 0];
        farmers.forEach(f => {
            let month = new Date(f.date).getMonth();
            if (month >= 0 && month < 6) monthlyData[month]++;
        });

        window.registrationsChart = new Chart(registrationsCtx, {
            type: 'line',
            data: {
                labels: ['يناير', 'فبراير', 'مارس', 'أبريل', 'مايو', 'يونيو'],
                datasets: [{
                    label: 'التسجيلات',
                    data: monthlyData,
                    borderColor: '#1C4B2D',
                    backgroundColor: 'rgba(28, 75, 45, 0.1)',
                    borderWidth: 3,
                    pointBackgroundColor: '#D4AF37',
                    pointBorderColor: '#1C4B2D',
                    tension: 0.4,
                    fill: true
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: { legend: { display: false } }
            }
        });
    }

    // Crops chart
    const cropsCtx = document.getElementById('cropsChart')?.getContext('2d');
    if (cropsCtx) {
        if (window.cropsChart) window.cropsChart.destroy();
        
        const cropsData = [45, 25, 20, 10]; // Default data

        window.cropsChart = new Chart(cropsCtx, {
            type: 'doughnut',
            data: {
                labels: ['الحبوب', 'الخضروات', 'أشجار الفاكهة', 'الأعلاف'],
                datasets: [{
                    data: cropsData,
                    backgroundColor: ['#1C4B2D', '#2E6B3E', '#D4AF37', '#8B4513'],
                    borderWidth: 0
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: {
                    legend: {
                        position: 'bottom',
                        labels: { color: '#1C4B2D', font: { family: 'Cairo' } }
                    }
                },
                cutout: '70%'
            }
        });
    }
}

// ===== Utility Functions =====

function showAlert(message, type = 'info') {
    const alertContainer = document.getElementById('alertsContainer');
    if (!alertContainer) {
        // Create alert container if it doesn't exist
        const container = document.createElement('div');
        container.id = 'alertsContainer';
        container.className = 'position-fixed top-0 end-0 p-3';
        container.style.zIndex = '1050';
        document.body.appendChild(container);
    }
    
    const alertId = 'alert-' + Date.now();
    
    const alertHtml = `
        <div id="${alertId}" class="alert alert-${type} alert-dismissible fade show" role="alert">
            <i class="fas fa-${type === 'success' ? 'check-circle' : type === 'danger' ? 'exclamation-triangle' : 'info-circle'}"></i>
            ${message}
            <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
        </div>
    `;
    
    alertContainer.insertAdjacentHTML('beforeend', alertHtml);
    
    // Auto remove after 5 seconds
    setTimeout(() => {
        const alert = document.getElementById(alertId);
        if (alert) {
            alert.remove();
        }
    }, 5000);
}

function addNotification(message, type = 'info') {
    let notification = {
        id: Date.now(),
        message: message,
        time: new Date(),
        read: false
    };
    notifications.unshift(notification);
    if (notifications.length > 10) notifications.pop();

    updateNotifications();
}

function updateNotifications() {
    let list = document.getElementById('notificationsList');
    let count = document.getElementById('notificationCount');

    if (list) {
        if (notifications.length === 0) {
            list.innerHTML = '<p style="text-align: center; color: var(--primary); padding: 20px;">لا توجد إشعارات</p>';
        } else {
            list.innerHTML = notifications.map(n => `
                <div class="notification-item ${n.read ? '' : 'unread'}">
                    <div class="notification-dot"></div>
                    <div class="notification-content">
                        <p>${n.message}</p>
                        <div class="notification-time">${getTimeAgo(n.time)}</div>
                    </div>
                </div>
            `).join('');
        }
    }

    if (count) {
        let unread = notifications.filter(n => !n.read).length;
        count.textContent = unread;
        count.style.display = unread > 0 ? 'flex' : 'none';
    }
}

function getTimeAgo(date) {
    let seconds = Math.floor((new Date() - new Date(date)) / 1000);
    let minutes = Math.floor(seconds / 60);
    let hours = Math.floor(minutes / 60);
    let days = Math.floor(hours / 24);

    if (days > 0) return `منذ ${days} يوم`;
    if (hours > 0) return `منذ ${hours} ساعة`;
    if (minutes > 0) return `منذ ${minutes} دقيقة`;
    return 'الآن';
}

function toggleNotifications() {
    document.getElementById('notificationsPanel').classList.toggle('active');
}

// ===== Details Modal =====

function viewFileDetails(fileId) {
    let f = farmers.find(x => x.id == fileId);
    if (!f) return;

    let modal = document.getElementById('detailsModal');
    if (!modal) return;

    let nameEl = document.getElementById('detailsName');
    let idEl = document.getElementById('detailsId');
    let contentEl = document.getElementById('detailsContent');

    if (nameEl) nameEl.textContent = f.name || 'غير محدد';
    if (idEl) idEl.textContent = `رقم الملف: #${f.id}`;

    if (contentEl) {
        contentEl.innerHTML = `
            <div class="details-section">
                <div class="details-section-title">
                    <i class="fas fa-user"></i> المعلومات الأساسية
                </div>
                <div class="details-grid">
                    <div class="details-item">
                        <div class="details-item-label">الاسم الكامل</div>
                        <div class="details-item-value">${f.name || 'غير محدد'}</div>
                    </div>
                    <div class="details-item">
                        <div class="details-item-label">رقم الهاتف</div>
                        <div class="details-item-value">${f.phone || 'غير محدد'}</div>
                    </div>
                    <div class="details-item">
                        <div class="details-item-label">الولاية</div>
                        <div class="details-item-value">${f.wilayaName || f.wilaya || 'غير محدد'}</div>
                    </div>
                    <div class="details-item">
                        <div class="details-item-label">المساحة</div>
                        <div class="details-item-value">${f.area || 0} هكتار</div>
                    </div>
                    <div class="details-item">
                        <div class="details-item-label">سنة الميلاد</div>
                        <div class="details-item-value">${f.birthYear || 'غير محدد'}</div>
                    </div>
                    <div class="details-item">
                        <div class="details-item-label">الجنس</div>
                        <div class="details-item-value">${f.sexe === 'male' ? 'ذكر' : f.sexe === 'female' ? 'أنثى' : 'غير محدد'}</div>
                    </div>
                </div>
            </div>

            <div class="details-section">
                <div class="details-section-title">
                    <i class="fas fa-graduation-cap"></i> المعلومات التعليمية والمهنية
                </div>
                <div class="details-grid">
                    <div class="details-item">
                        <div class="details-item-label">المستوى التعليمي</div>
                        <div class="details-item-value">${f.education || 'غير محدد'}</div>
                    </div>
                    <div class="details-item">
                        <div class="details-item-label">التكوين</div>
                        <div class="details-item-value">${f.formation || 'غير محدد'}</div>
                    </div>
                    <div class="details-item">
                        <div class="details-item-label">العنوان</div>
                        <div class="details-item-value">${f.adresse || 'غير محدد'}</div>
                    </div>
                </div>
            </div>

            <div class="details-section">
                <div class="details-section-title">
                    <i class="fas fa-paw"></i> المواشي
                </div>
                <div class="details-grid">
                    <div class="details-item">
                        <div class="details-item-label">الأبقار</div>
                        <div class="details-item-value">${f.bovins || 0}</div>
                    </div>
                    <div class="details-item">
                        <div class="details-item-label">الأغنام</div>
                        <div class="details-item-value">${f.ovins || 0}</div>
                    </div>
                    <div class="details-item">
                        <div class="details-item-label">الماعز</div>
                        <div class="details-item-value">${f.caprins || 0}</div>
                    </div>
                    <div class="details-item">
                        <div class="details-item-label">الخيول</div>
                        <div class="details-item-value">${f.equins || 0}</div>
                    </div>
                    <div class="details-item">
                        <div class="details-item-label">الدواجن</div>
                        <div class="details-item-value">${(parseInt(f.pouletsChair) || 0) + (parseInt(f.pouletsPondeuses) || 0)}</div>
                    </div>
                    <div class="details-item">
                        <div class="details-item-label">خلايا النحل</div>
                        <div class="details-item-value">${(parseInt(f.ruchesModernes) || 0) + (parseInt(f.ruchesTraditionnelles) || 0)}</div>
                    </div>
                </div>
            </div>

            <div class="details-section">
                <div class="details-section-title">
                    <i class="fas fa-seedling"></i> المساحات
                </div>
                <div class="details-grid">
                    <div class="details-item">
                        <div class="details-item-label">المساحة الجافة</div>
                        <div class="details-item-value">${f.superficieSeche || 0} هكتار</div>
                    </div>
                    <div class="details-item">
                        <div class="details-item-label">المساحة المروية</div>
                        <div class="details-item-value">${f.superficieIrriguee || 0} هكتار</div>
                    </div>
                    <div class="details-item">
                        <div class="details-item-label">المساحة الإجمالية</div>
                        <div class="details-item-value">${f.area || 0} هكتار</div>
                    </div>
                </div>
            </div>

            <div class="details-section">
                <div class="details-section-title">
                    <i class="fas fa-info-circle"></i> معلومات إضافية
                </div>
                <div class="details-grid">
                    <div class="details-item">
                        <div class="details-item-label">تاريخ التسجيل</div>
                        <div class="details-item-value">${new Date(f.date).toLocaleDateString('ar-DZ')}</div>
                    </div>
                    <div class="details-item">
                        <div class="details-item-label">الحالة</div>
                        <div class="details-item-value">${f.status === 'active' ? 'نشط' : f.status === 'pending' ? 'في الانتظار' : 'غير نشط'}</div>
                    </div>
                </div>
            </div>
        `;
    }

    modal.classList.add('active');
}

function closeDetailsModal() {
    let modal = document.getElementById('detailsModal');
    if (modal) {
        modal.classList.remove('active');
    }
}

// ===== Event Listeners =====

// Close modal when clicking outside
window.onclick = function (event) {
    let modal = document.getElementById('detailsModal');
    if (event.target === modal) {
        closeDetailsModal();
    }
    
    // Close notifications panel when clicking outside
    let panel = document.getElementById('notificationsPanel');
    let bell = document.querySelector('.notification-badge');
    if (panel && bell && !panel.contains(event.target) && !bell.contains(event.target)) {
        panel.classList.remove('active');
    }
};

// Update last update time
document.getElementById('lastUpdate').textContent = `آخر تحديث: ${new Date().toLocaleDateString('ar-DZ')}`;

// Initialize on page load
document.addEventListener('DOMContentLoaded', function() {
    // The main initialization is handled by the load event above
    console.log('DOM Content Loaded');
});
