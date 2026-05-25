from flask import Flask, render_template, request
import math

app = Flask(__name__)

def richardson_extrapolation(f, x, h, levels=4):
    D = [[0.0] * (levels + 1) for _ in range(levels + 1)]
    for i in range(levels + 1):
        hi = h / (2 ** i)
        D[i][0] = (f(x + hi) - f(x - hi)) / (2 * hi)
    for j in range(1, levels + 1):
        for i in range(j, levels + 1):
            D[i][j] = D[i][j-1] + (D[i][j-1] - D[i-1][j-1]) / (4**j - 1)
    return D

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/calculator', methods=['GET', 'POST'])
def calculator():
    result = None
    table = None
    error = None
    if request.method == 'POST':
        try:
            func_str = request.form['function']
            x_val = float(request.form['x'])
            h_val = float(request.form['h'])
            levels = int(request.form.get('levels', 4))
            allowed_names = {k: getattr(math, k) for k in dir(math) if not k.startswith('_')}
            def f(x):
                allowed_names['x'] = x
                return eval(func_str, {"__builtins__": {}}, allowed_names)
            table = richardson_extrapolation(f, x_val, h_val, levels)
            result = table[levels][levels]
        except Exception as e:
            error = f"Input error: {str(e)}"
    return render_template('calculator.html', result=result, table=table, error=error)

if __name__ == '__main__':
    app.run(debug=True)