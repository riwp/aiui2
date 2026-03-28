# FILE: requirements.txt
flask
google-generativeai
python-dotenv
requests
beautifulsoup4
youtube-transcript-api

# FILE: common.py
import os
import json
import requests
from pathlib import Path
from bs4 import BeautifulSoup
from youtube_transcript_api import YouTubeTranscriptApi

# PATH RESOLUTION (STRICT V6)
USER_HOME = Path.home() / "aiui2"
PROMPT_PATH = USER_HOME / "prompts"
OUTPUT_PATH = USER_HOME / "saved_outputs"
DATA_PATH = USER_HOME / "data"
TEMP_DIR = USER_HOME / "TEMP_DIRECTORY"
SECRETS_DIR = USER_HOME / "secrets"

FILE_CATEGORIES = ["AI", "Cooking", "General"]

def initialize_fs():
    # Programmatically initialize directories and categories
    for path in [PROMPT_PATH, OUTPUT_PATH, DATA_PATH, TEMP_DIR, SECRETS_DIR]:
        path.mkdir(parents=True, exist_ok=True)
    for cat in FILE_CATEGORIES:
        (OUTPUT_PATH / cat).mkdir(exist_ok=True)
    
    # Initialize JSON data file if missing
    drills_file = DATA_PATH / "boxing_drills.json"
    if not drills_file.exists():
        with open(drills_file, "w") as f:
            json.dump({"drills": []}, f)

def scrape_url(url):
    # User-Agent: Chrome/120. Extract p, h1-h6, and li.
    headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'}
    try:
        if "youtube.com" in url or "youtu.be" in url:
            video_id = None
            if "v=" in url: video_id = url.split("v=")[1].split("&")[0]
            elif "youtu.be/" in url: video_id = url.split("youtu.be/")[1].split("?")[0]
            if video_id:
                transcript = YouTubeTranscriptApi.get_transcript(video_id)
                return " ".join([t['text'] for t in transcript])
        
        res = requests.get(url, headers=headers, timeout=10)
        res.raise_for_status()
        soup = BeautifulSoup(res.text, 'html.parser')
        tags = soup.find_all(['p', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'li'])
        return "\n".join([t.get_text().strip() for t in tags if t.get_text().strip()])
    except Exception as e:
        return f"Ingestion Error: {str(e)}"

# FILE: gemini_helper.py
import os
import google.generativeai as genai
from dotenv import load_dotenv
from common import SECRETS_DIR

# AI Client Logic - Gemini 2.5 Flash
class GeminiBot:
    def __init__(self):
        load_dotenv(SECRETS_DIR / ".env")
        api_key = os.getenv("GEMINI_API_KEY")
        if api_key:
            genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel('gemini-2.5-flash')

    def ask(self, user_input, system_prompt=""):
        try:
            # Combine system instruction with user input
            full_prompt = f"SYSTEM: {system_prompt}\n\nUSER: {user_input}"
            response = self.model.generate_content(full_prompt)
            return response.text
        except Exception as e:
            return f"AI Error: {str(e)}"

# FILE: app.py
from flask import Flask, render_template, request, jsonify, send_from_directory
import os
import json
from pathlib import Path
from datetime import datetime
import common
from gemini_helper import GeminiBot

app = Flask(__name__, static_folder="static", template_folder="templates")
common.initialize_fs()
bot = GeminiBot()

# --- MAIN ASSISTANT ROUTES ---
@app.route('/')
def index():
    prompts = [f.name for f in common.PROMPT_PATH.glob("*.md")]
    return render_template('index.html', prompts=prompts, categories=common.FILE_CATEGORIES, active_page='home')

@app.route('/stream_insights', methods=['POST'])
def stream():
    data = request.json
    content = data.get('content', '')
    p_file = data.get('prompt_file', '')
    if content.startswith('http'):
        content = common.scrape_url(content)
    system_text = ""
    if p_file:
        p_path = common.PROMPT_PATH / p_file
        if p_path.exists():
            system_text = p_path.read_text(encoding='utf-8')
    return jsonify({"output": bot.ask(content, system_text)})

@app.route('/save_output', methods=['POST'])
def save_output():
    data = request.json
    cat = data.get('category', 'General')
    name = data.get('filename', 'output')
    text = data.get('content', '')
    ts = datetime.now().strftime("%Y%m%d_%H%M%S")
    fname = f"{ts}_{name.replace(' ', '_')}.md"
    fpath = common.OUTPUT_PATH / cat / fname
    fpath.write_text(text, encoding='utf-8')
    return jsonify({"status": "success", "file": fname})

# --- PROMPT MANAGEMENT ---
@app.route('/manage_prompts')
def manage_prompts():
    return render_template('manage_prompts.html', active_page='prompts')

@app.route('/list_prompts')
def list_prompts():
    files = [f.name for f in common.PROMPT_PATH.glob("*.md")]
    return jsonify(files)

@app.route('/get_prompt_content', methods=['POST'])
def get_prompt():
    fname = request.json.get('filename')
    path = common.PROMPT_PATH / fname
    return jsonify({"content": path.read_text(encoding='utf-8') if path.exists() else ""})

@app.route('/save_prompt', methods=['POST'])
def save_prompt():
    data = request.json
    fname = data.get('filename')
    if not fname.endswith('.md'): fname += '.md'
    (common.PROMPT_PATH / fname).write_text(data.get('content', ''), encoding='utf-8')
    return jsonify({"status": "success"})

@app.route('/delete_prompt', methods=['POST'])
def delete_prompt():
    fname = request.json.get('filename')
    path = common.PROMPT_PATH / fname
    if path.exists(): path.unlink()
    return jsonify({"status": "deleted"})

# --- BOXING DRILLS ROUTES ---
@app.route('/boxing_drills')
def boxing_drills():
    return render_template('boxing_drills.html', active_page='boxing')

@app.route('/load_drills')
def load_drills():
    path = common.DATA_PATH / "boxing_drills.json"
    with open(path, "r") as f:
        return jsonify(json.load(f))

@app.route('/save_drills', methods=['POST'])
def save_drills():
    path = common.DATA_PATH / "boxing_drills.json"
    with open(path, "w") as f:
        json.dump(request.json, f)
    return jsonify({"status": "success"})

# --- OUTPUT BROWSER ---
@app.route('/view_outputs')
def view_outputs():
    structure = {}
    for cat in common.FILE_CATEGORIES:
        files = sorted([f.name for f in (common.OUTPUT_PATH / cat).glob("*.md")], reverse=True)
        structure[cat] = files
    return render_template('view_outputs.html', structure=structure, active_page='outputs')

@app.route('/read_output/<category>/<filename>')
def read_output(category, filename):
    return send_from_directory(common.OUTPUT_PATH / category, filename)

if __name__ == '__main__':
    # Start on Port 5020 per spec
    app.run(host="0.0.0.0", port=5020)

# FILE: static/styles.css
:root {
    --primary: #1A73E8;
    --bg: #F0F2F5;
    --surface: #FFFFFF;
    --text: #3C4043;
    --shadow: 0 1px 3px rgba(0,0,0,0.12);
    --success: #34A853;
    --danger: #D93025;
}

body {
    margin: 0;
    font-family: 'Segoe UI', Tahoma, sans-serif;
    background-color: var(--bg);
    color: var(--text);
}

.nav-header {
    background: var(--primary);
    color: white;
    position: sticky;
    top: 0;
    z-index: 1000;
    box-shadow: 0 2px 5px rgba(0,0,0,0.2);
}

.nav-container {
    max-width: 900px;
    margin: 0 auto;
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 0 15px;
    height: 64px;
}

.nav-links { display: flex; gap: 8px; }

.nav-links a {
    color: rgba(255,255,255,0.85);
    text-decoration: none;
    font-weight: 500;
    padding: 10px 14px;
    border-radius: 4px;
    font-size: 14px;
    transition: background 0.2s;
    min-height: 44px;
    display: flex;
    align-items: center;
}

.nav-links a:hover, .nav-links a.active {
    color: white;
    background: rgba(255,255,255,0.15);
}

.main-content {
    max-width: 900px;
    margin: 24px auto;
    padding: 0 15px;
}

.card {
    background: var(--surface);
    border-radius: 8px;
    box-shadow: var(--shadow);
    padding: 24px;
    margin-bottom: 24px;
}

h3 { margin-top: 0; color: #202124; }

textarea, input, select {
    width: 100%;
    padding: 12px;
    margin: 8px 0;
    border: 1px solid #DADCE0;
    border-radius: 4px;
    box-sizing: border-box;
    font-size: 16px;
}

textarea { min-height: 150px; resize: vertical; }

.btn {
    padding: 12px 24px;
    border: none;
    border-radius: 4px;
    font-weight: 600;
    cursor: pointer;
    font-size: 14px;
    transition: filter 0.2s;
}

.btn:active { filter: brightness(0.9); }
.btn-primary { background: var(--primary); color: white; }
.btn-success { background: var(--success); color: white; }
.btn-danger { background: var(--danger); color: white; }

/* Table Styles for Drills */
.table-wrapper { overflow-x: auto; margin-top: 15px; }
table { width: 100%; border-collapse: collapse; background: white; }
th, td { text-align: left; padding: 12px; border-bottom: 1px solid #eee; }
th { background: #f8f9fa; font-weight: 600; cursor: pointer; }
th:hover { background: #f1f3f4; }
.comments-cell { font-size: 13px; color: #5f6368; max-width: 300px; white-space: pre-wrap; }

@media (max-width: 600px) {
    .nav-container { flex-direction: column; height: auto; padding: 10px; }
    .nav-links { width: 100%; justify-content: space-around; margin-top: 10px; flex-wrap: wrap; }
    .nav-links a { font-size: 12px; padding: 8px; flex: 1; justify-content: center; }
}

# FILE: templates/base.html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>CM AI Assistant</title>
    <link rel="stylesheet" href="/static/styles.css">
</head>
<body>
    <nav class="nav-header">
        <div class="nav-container">
            <div style="font-weight: 700; font-size: 1.3rem; letter-spacing: -0.5px;">CM AI</div>
            <div class="nav-links">
                <a href="/" class="{% if active_page == 'home' %}active{% endif %}">Home</a>
                <a href="/manage_prompts" class="{% if active_page == 'prompts' %}active{% endif %}">Prompts</a>
                <a href="/boxing_drills" class="{% if active_page == 'boxing' %}active{% endif %}">Drills</a>
                <a href="/view_outputs" class="{% if active_page == 'outputs' %}active{% endif %}">Outputs</a>
            </div>
        </div>
    </nav>
    <div class="main-content">
        {% block content %}{% endblock %}
    </div>
</body>
</html>

# FILE: templates/index.html
{% extends 'base.html' %}
{% block content %}
<div class="card">
    <h3>Input</h3>
    <select id="p_file">
        <option value="">No System Prompt (General AI)</option>
        {% for p in prompts %}<option value="{{p}}">{{p}}</option>{% endfor %}
    </select>
    <textarea id="u_input" placeholder="Paste a URL or raw text..."></textarea>
    <button class="btn btn-primary" id="run_btn" onclick="runAI()">Generate Insight</button>
</div>

<div class="card">
    <h3>Output</h3>
    <textarea id="output_box" readonly placeholder="Result will appear here..."></textarea>
    <div style="display: flex; gap: 10px; margin-top: 15px;">
        <input type="text" id="save_name" placeholder="Filename..." style="flex: 2;">
        <select id="save_cat" style="flex: 1;">
            {% for cat in categories %}<option value="{{cat}}">{{cat}}</option>{% endfor %}
        </select>
        <button class="btn btn-success" onclick="saveToDisk()">Save Output</button>
    </div>
</div>

<script>
    async function runAI() {
        const btn = document.getElementById('run_btn');
        const out = document.getElementById('output_box');
        btn.innerText = "Thinking..."; btn.disabled = true;
        try {
            const res = await fetch('/stream_insights', {
                method: 'POST',
                headers: {'Content-Type': 'application/json'},
                body: JSON.stringify({
                    content: document.getElementById('u_input').value,
                    prompt_file: document.getElementById('p_file').value
                })
            });
            const d = await res.json();
            out.value = d.output;
        } catch(e) { out.value = "Error: " + e; }
        btn.innerText = "Generate Insight"; btn.disabled = false;
    }

    async function saveToDisk() {
        const text = document.getElementById('output_box').value;
        if(!text) return alert("Output empty");
        const res = await fetch('/save_output', {
            method: 'POST',
            headers: {'Content-Type': 'application/json'},
            body: JSON.stringify({
                content: text,
                filename: document.getElementById('save_name').value || 'insight',
                category: document.getElementById('save_cat').value
            })
        });
        const d = await res.json();
        if(d.status === 'success') alert('Saved: ' + d.file);
    }
</script>
{% endblock %}

# FILE: templates/manage_prompts.html
{% extends 'base.html' %}
{% block content %}
<div class="card">
    <h3>Prompt Editor</h3>
    <select id="lib_sel" onchange="loadPrompt()">
        <option value="">Select a prompt to edit...</option>
    </select>
    <textarea id="lib_text" placeholder="System instructions..."></textarea>
    <div style="display: flex; gap: 10px;">
        <button class="btn btn-success" onclick="savePrompt(false)">Save Changes</button>
        <button class="btn btn-danger" onclick="deletePrompt()">Delete</button>
    </div>
</div>

<div class="card">
    <h3>New Library Entry</h3>
    <input type="text" id="new_fname" placeholder="Filename (e.g., recipe_summarizer)">
    <textarea id="new_text" placeholder="Enter system instructions..."></textarea>
    <button class="btn btn-primary" onclick="savePrompt(true)">Add Prompt</button>
</div>

<script>
    async function loadList() {
        const res = await fetch('/list_prompts');
        const files = await res.json();
        const sel = document.getElementById('lib_sel');
        sel.innerHTML = '<option value="">Select a prompt to edit...</option>';
        files.forEach(f => sel.innerHTML += `<option value="${f}">${f}</option>`);
    }

    async function loadPrompt() {
        const f = document.getElementById('lib_sel').value;
        if(!f) return;
        const res = await fetch('/get_prompt_content', {
            method: 'POST', headers: {'Content-Type': 'application/json'},
            body: JSON.stringify({filename: f})
        });
        const d = await res.json();
        document.getElementById('lib_text').value = d.content;
    }

    async function savePrompt(isNew) {
        const filename = isNew ? document.getElementById('new_fname').value : document.getElementById('lib_sel').value;
        const content = isNew ? document.getElementById('new_text').value : document.getElementById('lib_text').value;
        if(!filename) return alert("Missing filename");
        await fetch('/save_prompt', {
            method: 'POST', headers: {'Content-Type': 'application/json'},
            body: JSON.stringify({filename, content})
        });
        if(isNew) { document.getElementById('new_fname').value = ''; document.getElementById('new_text').value = ''; }
        loadList(); alert('Prompt Saved');
    }

    async function deletePrompt() {
        const f = document.getElementById('lib_sel').value;
        if(!f || !confirm('Permanently delete ' + f + '?')) return;
        await fetch('/delete_prompt', {
            method: 'POST', headers: {'Content-Type': 'application/json'},
            body: JSON.stringify({filename: f})
        });
        document.getElementById('lib_text').value = '';
        loadList();
    }
    loadList();
</script>
{% endblock %}

# FILE: templates/boxing_drills.html
{% extends 'base.html' %}
{% block content %}
<div class="card">
    <div style="display: flex; justify-content: space-between; align-items: center;">
        <h3>Boxing Drills Tracker</h3>
        <button class="btn btn-primary" onclick="toggleAdd()">+ Add Drill</button>
    </div>

    <div id="add_zone" style="display:none; margin-top: 20px; border-top: 1px solid #eee; padding-top: 15px;">
        <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 10px;">
            <input type="text" id="in_cat" placeholder="Category (e.g. Footwork)">
            <input type="text" id="in_title" placeholder="Drill Title">
        </div>
        <input type="text" id="in_url" placeholder="Video/Reference URL">
        <textarea id="in_comm" placeholder="Technical notes/combinations..." style="min-height: 80px;"></textarea>
        <button class="btn btn-success" onclick="saveNewRow()">Save Drill</button>
    </div>

    <div class="table-wrapper">
        <table id="drillsTable">
            <thead>
                <tr>
                    <th onclick="sortDrills('category')">Category ↕</th>
                    <th onclick="sortDrills('title')">Title ↕</th>
                    <th>Comments</th>
                    <th>Action</th>
                </tr>
            </thead>
            <tbody></tbody>
        </table>
    </div>
    <div id="status" style="font-size: 12px; color: #888; margin-top: 10px;"></div>
</div>

<script>
    let drillsData = [];
    let sortDir = 1;

    async function load() {
        const r = await fetch('/load_drills');
        const d = await r.json();
        drillsData = d.drills || [];
        render();
    }

    function render() {
        const body = document.querySelector('#drillsTable tbody');
        body.innerHTML = '';
        drillsData.forEach((row, i) => {
            const tr = document.createElement('tr');
            tr.innerHTML = `
                <td>${row.category}</td>
                <td><a href="${row.url}" target="_blank" style="color:var(--primary); text-decoration:none;">${row.title}</a></td>
                <td><div class="comments-cell">${row.comments}</div></td>
                <td><button class="btn btn-danger" style="padding: 5px 10px;" onclick="delRow(${i})">Delete</button></td>
            `;
            body.appendChild(tr);
        });
    }

    function toggleAdd() { const z = document.getElementById('add_zone'); z.style.display = z.style.display === 'none' ? 'block' : 'none'; }

    async function saveNewRow() {
        const category = document.getElementById('in_cat').value;
        const title = document.getElementById('in_title').value;
        const url = document.getElementById('in_url').value;
        const comments = document.getElementById('in_comm').value;
        if(!title || !url) return alert("Title and URL required");
        
        drillsData.push({category, title, url, comments});
        await sync();
        toggleAdd();
        document.querySelectorAll('#add_zone input, #add_zone textarea').forEach(i => i.value = '');
    }

    async function delRow(i) {
        if(!confirm("Delete this drill?")) return;
        drillsData.splice(i, 1);
        await sync();
    }

    async function sync() {
        document.getElementById('status').innerText = "Saving...";
        await fetch('/save_drills', {
            method: 'POST',
            headers: {'Content-Type': 'application/json'},
            body: JSON.stringify({drills: drillsData})
        });
        document.getElementById('status').innerText = "Sync complete.";
        render();
    }

    function sortDrills(key) {
        sortDir *= -1;
        drillsData.sort((a,b) => (a[key] > b[key] ? 1 : -1) * sortDir);
        render();
    }

    load();
</script>
{% endblock %}

# FILE: templates/view_outputs.html
{% extends 'base.html' %}
{% block content %}
<div class="card">
    <h3>Saved AI Outputs</h3>
    {% for cat, files in structure.items() %}
    <div style="margin-bottom: 25px;">
        <h4 style="color: var(--primary); border-bottom: 2px solid #eee; padding-bottom: 5px;">{{ cat }}</h4>
        {% if files %}
            <div style="display: grid; gap: 8px;">
                {% for f in files %}
                <div style="display: flex; justify-content: space-between; align-items: center; background: #f8f9fa; padding: 12px; border-radius: 4px;">
                    <span style="font-size: 14px; color: #444;">{{ f }}</span>
                    <a href="/read_output/{{ cat }}/{{ f }}" target="_blank" class="btn btn-primary" style="padding: 6px 12px; text-decoration: none; font-size: 12px;">Open</a>
                </div>
                {% endfor %}
            </div>
        {% else %}
            <p style="font-size: 13px; color: #888;">No files in this category yet.</p>
        {% endif %}
    </div>
    {% endfor %}
</div>
{% endblock %}

# FILE: setup.sh
#!/bin/bash
# CM Assistant Deployment Script (V6)

echo "--- Deploying CM AI Assistant ---"
mkdir -p ~/aiui2/secrets
mkdir -p ~/aiui2/prompts
mkdir -p ~/aiui2/data
mkdir -p ~/aiui2/saved_outputs/AI
mkdir -p ~/aiui2/saved_outputs/Cooking
mkdir -p ~/aiui2/saved_outputs/General
mkdir -p ~/aiui2/TEMP_DIRECTORY

# Setup Python Environment
python3 -m venv venv
source venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt

# Initial Data Check
if [ ! -f ~/aiui2/secrets/.env ]; then
    echo "GEMINI_API_KEY=your_key_here" > ~/aiui2/secrets/.env
    echo "!!! ACTION REQUIRED: Add your Gemini API Key to ~/aiui2/secrets/.env !!!"
fi

echo "--- Deployment Complete ---"
echo "To start: source venv/bin/activate && python3 app.py"