from flask import Flask, render_template, request, jsonify
from math_engine import simulate_flood, calculate_routes, validate_inputs

app = Flask(__name__)

@app.get('/')
def index():
    return render_template('index.html')

@app.get('/api/health')
def health():
    return jsonify({'status': 'ok', 'project': 'MATHLAB FLOOD INTELLIGENCE'})

@app.post('/api/simulate')
def simulate():
    try:
        values = validate_inputs(request.get_json(silent=True) or {})
        return jsonify(simulate_flood(**values))
    except (ValueError, TypeError) as exc:
        return jsonify({'error': str(exc)}), 400

@app.post('/api/routes')
def routes():
    data = request.get_json(silent=True) or {}
    try:
        values = validate_inputs(data)
        simulation = simulate_flood(**values)
        start, end = data.get('start'), data.get('destination')
        if not isinstance(start, dict) or not isinstance(end, dict):
            raise ValueError('Select a start point and a destination on the map.')
        result = calculate_routes(simulation['risk_grid'], start.get('row'), start.get('col'), end.get('row'), end.get('col'))
        return jsonify({'simulation': simulation, 'routes': result})
    except (ValueError, TypeError) as exc:
        return jsonify({'error': str(exc)}), 400

if __name__ == '__main__':
    import os
    port = int(os.environ.get('PORT', '5000'))
    app.run(host='0.0.0.0', port=port, debug=False)
