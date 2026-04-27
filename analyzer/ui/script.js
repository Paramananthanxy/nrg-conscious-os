// NRG Dashboard JavaScript

const API_BASE = "http://127.0.0.1:8000/api";

// ─────────────────────────────────────────────────────────
// NAVIGATION
// ─────────────────────────────────────────────────────────

document.querySelectorAll(".sidebar a").forEach(link => {
    link.addEventListener("click", (e) => {
        e.preventDefault();
        const target = link.getAttribute("href").substring(1);
        
        // Hide all sections
        document.querySelectorAll(".section").forEach(s => {
            s.classList.remove("active");
        });
        
        // Show target section
        document.getElementById(target).classList.add("active");
        
        // Update active nav
        document.querySelectorAll(".sidebar a").forEach(a => {
            a.classList.remove("active");
        });
        link.classList.add("active");
        
        // Load section-specific data
        if (target === "memory") loadMemory();
        if (target === "tasks") loadTasks();
        if (target === "matrix") loadGraph();
    });
});

// ─────────────────────────────────────────────────────────
// CHAT FUNCTIONALITY
// ─────────────────────────────────────────────────────────

async function sendMessage() {
    const input = document.getElementById("userInput");
    const message = input.value.trim();
    
    if (!message) return;
    
    // Display user message
    addMessage(message, "user");
    input.value = "";
    
    try {
        const response = await fetch(`${API_BASE}/chat`, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ message })
        });
        
        const data = await response.json();
        
        if (data.success) {
            addMessage(data.response, "ai");
            console.log("Inner thought:", data.inner_thought);
            console.log("Emotion:", data.emotion);
        }
    } catch (error) {
        addMessage("Error connecting to NRG: " + error.message, "ai");
    }
}

function addMessage(text, sender) {
    const messagesDiv = document.getElementById("messages");
    const msgEl = document.createElement("div");
    msgEl.className = `message ${sender}`;
    msgEl.textContent = text;
    messagesDiv.appendChild(msgEl);
    messagesDiv.scrollTop = messagesDiv.scrollHeight;
}

document.getElementById("userInput").addEventListener("keypress", (e) => {
    if (e.key === "Enter") sendMessage();
});

// ─────────────────────────────────────────────────────────
// MEMORY FUNCTIONS
// ─────────────────────────────────────────────────────────

async function loadMemory() {
    try {
        const [memoryRes, statsRes] = await Promise.all([
            fetch(`${API_BASE}/memory`),
            fetch(`${API_BASE}/memory/stats`)
        ]);
        
        const memory = await memoryRes.json();
        const stats = await statsRes.json();
        
        if (memory.success) {
            displayMemories(memory.memories);
        }
        
        if (stats.success) {
            displayMemoryStats(stats.stats);
        }
    } catch (error) {
        console.error("Memory load error:", error);
    }
}

function displayMemories(memories) {
    const list = document.getElementById("memoryList");
    list.innerHTML = "";
    
    memories.slice(-10).reverse().forEach(entry => {
        const el = document.createElement("div");
        el.className = "memory-entry";
        el.innerHTML = `
            <div class="memory-user">👤 You: ${entry.user.substring(0, 50)}...</div>
            <div class="memory-response">🤖 NRG: ${(entry.nrg || "").substring(0, 50)}...</div>
            <div class="memory-meta">
                ${entry.emotion || "neutral"} • ${entry.domain || "general"}
            </div>
        `;
        list.appendChild(el);
    });
}

function displayMemoryStats(stats) {
    const statsDiv = document.getElementById("memoryStats");
    const domains = Object.entries(stats.domains || {})
        .map(([k, v]) => `${k}: ${v}`)
        .join(" | ");
    
    statsDiv.innerHTML = `
        <strong>Total Memories:</strong> ${stats.total_entries}<br>
        <strong>Domains:</strong> ${domains}<br>
        <strong>Oldest:</strong> ${stats.oldest?.substring(0, 10) || "None"}
    `;
}

async function searchMemories() {
    const query = document.getElementById("searchQuery").value;
    if (!query) {
        loadMemory();
        return;
    }
    
    try {
        const response = await fetch(`${API_BASE}/memory/search?query=${query}`);
        const data = await response.json();
        
        if (data.success) {
            displayMemories(data.results);
        }
    } catch (error) {
        console.error("Search error:", error);
    }
}

// ─────────────────────────────────────────────────────────
// TASKS FUNCTIONS
// ─────────────────────────────────────────────────────────

async function loadTasks() {
    try {
        const [tasksRes, gradeRes] = await Promise.all([
            fetch(`${API_BASE}/tasks/today`),
            fetch(`${API_BASE}/tasks/grade`)
        ]);
        
        const tasks = await tasksRes.json();
        const grade = await gradeRes.json();
        
        if (tasks.success) {
            displayTasks(tasks.tasks);
        }
        
        if (grade.success && grade.grade) {
            displayGrade(grade.grade);
        }
    } catch (error) {
        console.error("Tasks load error:", error);
    }
}

function displayTasks(tasksData) {
    const list = document.getElementById("tasksList");
    list.innerHTML = "";
    
    tasksData.tasks?.forEach((task, idx) => {
        const el = document.createElement("div");
        el.className = `task-item ${task.status || "pending"}`;
        
        const priority = task.priority || "medium";
        
        el.innerHTML = `
            <div class="task-info">
                <div class="task-title">${task.title}</div>
                <div class="task-meta">
                    <span class="task-priority ${priority}">${priority}</span>
                    ${task.estimated_duration}
                </div>
            </div>
            <input 
                type="checkbox" 
                class="task-checkbox"
                ${task.status === "done" ? "checked" : ""}
                onchange="updateTask(${idx}, this.checked)"
            >
        `;
        list.appendChild(el);
    });
}

function displayGrade(gradeData) {
    const gradeDiv = document.getElementById("taskGrade");
    if (typeof gradeData === "string") {
        gradeDiv.innerHTML = `<div class="grade-letter">${gradeData}</div>`;
    } else {
        const completion = (gradeData.completion_rate * 100).toFixed(1);
        gradeDiv.innerHTML = `
            <div class="grade-letter">${gradeData.grade}</div>
            <div>${gradeData.completed}/${gradeData.total} tasks completed (${completion}%)</div>
        `;
    }
}

async function updateTask(index, completed) {
    try {
        const response = await fetch(`${API_BASE}/tasks/complete`, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({
                task_index: index,
                status: completed ? "done" : "pending"
            })
        });
        
        const data = await response.json();
        if (data.success) {
            loadTasks();
        }
    } catch (error) {
        console.error("Update error:", error);
    }
}

// ─────────────────────────────────────────────────────────
// GRAPH FUNCTIONS
// ─────────────────────────────────────────────────────────

async function loadGraph() {
    try {
        const response = await fetch(`${API_BASE}/graph/visualization`);
        const data = await response.json();
        
        if (data.success) {
            displayGraphInfo(data.visualization);
        }
    } catch (error) {
        console.error("Graph load error:", error);
    }
}

function displayGraphInfo(viz) {
    const info = document.getElementById("graphInfo");
    info.innerHTML = `
        <strong>Neural Nodes:</strong> ${viz.total_nodes}<br>
        <strong>Associations:</strong> ${viz.total_edges}<br>
        <p style="margin-top: 10px; font-size: 12px;">
            For interactive 3D visualization, integrate Vis.js library
        </p>
    `;
}

// ─────────────────────────────────────────────────────────
// INITIALIZATION
// ─────────────────────────────────────────────────────────

document.addEventListener("DOMContentLoaded", () => {
    console.log("🚀 NRG Dashboard Loaded");
    // Load initial data
    loadTasks();
});
