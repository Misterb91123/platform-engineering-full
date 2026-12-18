from flask import Flask, jsonify
import datetime, platform


today_date = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
name = 'Aneh Binda'
host_name = platform.node()
app = Flask(__name__)

@app.route('/api/v1/details')
def details(): 
    return jsonify({
        'time': today_date,
        'hostname': host_name,
        'message': 'You are doing great, Mr. You have come a long way!!!!! '
    })

@app.route('/api/v1/health')
def health():
    return jsonify({
        'status': 'up'
    }), 200

if __name__ == '__main__':
    app.run(debug=True, host="0.0.0.0")