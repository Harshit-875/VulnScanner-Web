from flask import Flask, request, jsonify, render_template
from scanner_logic import run_scan
import re

app = Flask(__name__)

@app.route('/')
def index():
    # Serves the HTML page from the 'templates' folder
    return render_template('index.html')

@app.route('/scan', methods=['POST'])
def scan():
    data = request.get_json()
    target_url = data.get('url')
    
    if not target_url:
        return jsonify({"error": "URL is required"}), 400
    
    # Basic validation
    if not re.match(r'^https?://', target_url):
        return jsonify({"error": "Please include http:// or https://"}), 400
    
    print(f"[WEB] Scan requested for: {target_url}")
    
    try:
        # Run the scanner
        logs = run_scan(target_url)
        return jsonify({
            "status": "completed",
            "logs": logs
        })
    except Exception as e:
        print(f"[WEB] Error: {e}")
        return jsonify({"error": f"Scanning failed: {str(e)}"}), 500

if __name__ == '__main__':
    # debug=True auto-restarts when you change code
    app.run(debug=True, host='127.0.0.1', port=5000)