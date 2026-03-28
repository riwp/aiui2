import sys
from pathlib import Path
ROOT = Path.home() / "aiui2"
if str(ROOT / "02_scripts") not in sys.path:
    sys.path.append(str(ROOT / "02_scripts"))

from flask import Flask, render_template, request, jsonify, redirect, url_for, send_from_directory
import os
import subprocess
from common import DATA_DIR, PROMPTS_DIR, OUTPUTS_DIR, load_drills, save_drills, get_outputs

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/code')
def code_evolution():
    code_prompt_path = PROMPTS_DIR / "Code.md"
    current_prompt = ""
    if code_prompt_path.exists():
        current_prompt = code_prompt_path.read_text()
    return render_template('code.html', current_prompt=current_prompt)

@app.route('/run_enhancement', methods=['POST'])
def run_enhancement():
    user_instructions = request.form.get('instructions')
    if not user_instructions:
        return jsonify({"status": "error", "message": "No instructions provided"}), 400
    
    try:
        # 1. Create temporary instruction file for the builder
        instr_path = ROOT / "evolution_instructions.txt"
        instr_path.write_text(user_instructions)
        
        # 2. Trigger manifest generation and enhancement
        # This calls the existing build_repo.py logic. 
        # Note: In a production setup, this would run gemini_client via manifest_manager.
        cmd = [sys.executable, str(ROOT / "02_scripts" / "build_repo.py"), "--enhance", str(instr_path)]
        subprocess.Popen(cmd) # Run in background as it restarts the service
        
        return jsonify({"status": "success", "message": "Evolution started. System will restart shortly."})
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500

@app.route('/manage_prompts', methods=['GET', 'POST'])
def manage_prompts():
    if request.method == 'POST':
        filename = request.form.get('filename')
        content = request.form.get('content')
        if filename and content:
            if not filename.endswith('.md'):
                filename += '.md'
            (PROMPTS_DIR / filename).write_text(content)
        return redirect(url_for('manage_prompts'))

    prompts = []
    for f in PROMPTS_DIR.glob("*.md"):
        prompts.append({"name": f.name, "content": f.read_text()})
    return render_template('manage_prompts.html', prompts=prompts)

@app.route('/delete_prompt/<filename>')
def delete_prompt(filename):
    file_path = PROMPTS_DIR / filename
    if file_path.exists():
        file_path.unlink()
    return redirect(url_for('manage_prompts'))

@app.route('/boxing_drills', methods=['GET', 'POST'])
def boxing_drills():
    drills = load_drills()
    if request.method == 'POST':
        action = request.form.get('action')
        if action == 'add':
            new_drill = {
                "category": request.form.get('category'),
                "title": request.form.get('title'),
                "url": request.form.get('url'),
                "comments": request.form.get('comments')
            }
            drills.append(new_drill)
            save_drills(drills)
        elif action == 'delete':
            index = int(request.form.get('index'))
            if 0 <= index < len(drills):
                drills.pop(index)
                save_drills(drills)
        return redirect(url_for('boxing_drills'))
    
    return render_template('boxing_drills.html', drills=drills)

@app.route('/view_outputs')
def view_outputs():
    outputs = get_outputs()
    return render_template('view_outputs.html', outputs=outputs)

@app.route('/download_output/<path:filename>')
def download_output(filename):
    return send_from_directory(OUTPUTS_DIR, filename)

if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5020, debug=True, use_reloader=False)