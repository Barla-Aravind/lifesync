const API_BASE = 'http://localhost';
let currentUser = null;

// Check if logged in
window.addEventListener('load', () => {
    const token = localStorage.getItem('token');
    if (token) {
        showApp();
        loadDashboard();
    } else {
        showLoginModal();
    }
});

// Auth Functions
function loginUser(e) {
    e.preventDefault();
    const username = document.getElementById('loginUsername').value;
    const password = document.getElementById('loginPassword').value;

    fetch(`${API_BASE}:8000/login`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ username, password })
    })
    .then(r => r.json())
    .then(data => {
        if (data.access_token) {
            localStorage.setItem('token', data.access_token);
            localStorage.setItem('user_id', data.user_id);
            localStorage.setItem('username', data.username);
            currentUser = data;
            showApp();
            loadDashboard();
        } else {
            alert('Login failed');
        }
    })
    .catch(e => {
        console.error(e);
        alert('Error: ' + e.message);
    });
}

function registerUser(e) {
    e.preventDefault();
    const username = document.getElementById('regUsername').value;
    const email = document.getElementById('regEmail').value;
    const password = document.getElementById('regPassword').value;
    const first_name = document.getElementById('regFirstName').value;
    const last_name = document.getElementById('regLastName').value;

    fetch(`${API_BASE}:8000/register`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ username, email, password, first_name, last_name })
    })
    .then(r => r.json())
    .then(data => {
        if (data.id) {
            alert('Registration successful! Please login.');
            switchAuthTab('login');
        } else {
            alert('Registration failed');
        }
    })
    .catch(e => alert('Error: ' + e.message));
}

function logout() {
    localStorage.clear();
    location.reload();
}

// UI Functions
function showLoginModal() {
    document.getElementById('loginModal').classList.add('active');
    document.querySelector('.app').style.display = 'none';
}

function showApp() {
    document.getElementById('loginModal').classList.remove('active');
    document.querySelector('.app').style.display = 'flex';
    document.getElementById('username').innerText = localStorage.getItem('username');
}

function switchTab(tabName) {
    document.querySelectorAll('.tab-content').forEach(t => t.classList.remove('active'));
    document.querySelectorAll('.tab-btn').forEach(b => b.classList.remove('active'));
    document.getElementById(tabName).classList.add('active');
    event.target.classList.add('active');
}

function switchAuthTab(tabName) {
    document.getElementById('loginForm').style.display = tabName === 'login' ? 'flex' : 'none';
    document.getElementById('registerForm').style.display = tabName === 'register' ? 'flex' : 'none';
    document.querySelectorAll('.tabs .tab-btn').forEach((b, i) => {
        b.classList.toggle('active', (i === 0 && tabName === 'login') || (i === 1 && tabName === 'register'));
    });
}

function openModal(id) {
    document.getElementById(id).classList.add('active');
}

function closeModal(id) {
    document.getElementById(id).classList.remove('active');
}

// Load Dashboard Data
function loadDashboard() {
    const userId = localStorage.getItem('user_id');
    
    // Load gamification
    fetch(`${API_BASE}:8004/user/${userId}/rpg-state`)
        .then(r => r.json())
        .then(data => {
            document.getElementById('level').innerText = data.level || 0;
            document.getElementById('xp-display').innerText = (data.total_xp || 0) + ' XP';
            document.getElementById('xpFill').style.width = ((data.total_xp || 0) % 1000) / 10 + '%';
            document.getElementById('rank').innerText = data.rank || 'Novice Developer';
            document.getElementById('streak').innerText = data.current_streak || 0;
        })
        .catch(e => console.error(e));

    // Load workouts
    fetch(`${API_BASE}:8001/exercises`)
        .then(r => r.json())
        .then(data => {
            const list = document.getElementById('exerciseList');
            list.innerHTML = data.exercises.map(e => 
                `<div class="list-item">${e.name} - ${e.muscle}</div>`
            ).join('');
            document.getElementById('workoutCount').innerText = data.exercises.length;
        });

    // Load nutrition
    fetch(`${API_BASE}:8002/daily-summary/${userId}`)
        .then(r => r.json())
        .then(data => {
            document.getElementById('calories').innerText = Math.round(data.calories || 0);
            document.getElementById('protein').innerText = Math.round(data.protein || 0);
            document.getElementById('carbs').innerText = Math.round(data.carbs || 0);
            document.getElementById('fats').innerText = Math.round(data.fats || 0);
        })
        .catch(e => console.error(e));
}

// Log Workout
function logWorkout(e) {
    e.preventDefault();
    const userId = localStorage.getItem('user_id');
    const exercise = document.getElementById('exercise').value;
    const reps = parseInt(document.getElementById('reps').value);
    const weight = parseFloat(document.getElementById('weight').value);
    const rpe = parseInt(document.getElementById('rpe').value);

    // Create session
    fetch(`${API_BASE}:8001/sessions`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ user_id: userId, workout_date: new Date().toISOString() })
    })
    .then(r => r.json())
    .then(data => {
        const sessionId = data.session_id;

        // Log set
        fetch(`${API_BASE}:8001/sessions/${sessionId}/sets`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ exercise_name: exercise, reps, weight, rpe })
        })
        .then(r => r.json())
        .then(() => {
            // Award XP
            return fetch(`${API_BASE}:8004/user/${userId}/award-xp`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ activity: `Logged ${exercise}`, xp_points: 100 })
            });
        })
        .then(() => {
            alert('✅ Workout logged! +100 XP');
            closeModal('workoutModal');
            loadDashboard();
        })
        .catch(e => alert('Error: ' + e.message));
    });
}

// Log Meal
function logMeal(e) {
    e.preventDefault();
    const userId = localStorage.getItem('user_id');
    const mealName = document.getElementById('mealName').value;
    const protein = parseFloat(document.getElementById('protein').value);
    const carbs = parseFloat(document.getElementById('carbs').value);
    const fats = parseFloat(document.getElementById('fats').value);

    fetch(`${API_BASE}:8002/meal-logs`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
            user_id: userId,
            meal_name: mealName,
            protein_grams: protein,
            carbs_grams: carbs,
            fats_grams: fats,
            meal_date: new Date().toISOString()
        })
    })
    .then(r => r.json())
    .then(() => {
        alert('✅ Meal logged!');
        closeModal('mealModal');
        loadDashboard();
    })
    .catch(e => alert('Error: ' + e.message));
}

// Pomodoro Timer
function startPomodoro() {
    let minutes = 25 * 60;
    const timer = setInterval(() => {
        const mins = Math.floor(minutes / 60);
        const secs = minutes % 60;
        document.getElementById('pomodoroTimer').innerText = 
            `${mins}:${secs.toString().padStart(2, '0')}`;
        minutes--;
        if (minutes < 0) {
            clearInterval(timer);
            alert('Pomodoro complete!');
        }
    }, 1000);
}
