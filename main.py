from flask import Flask, render_template, request, redirect, url_for, send_from_directory
app = Flask(__name__)

def determinant(mat): #основа
    n = len(mat) #копировалка
    a = [list(map(float, row)) for row in mat]
    det = 1.0
    for i in range(n):
        pivot = i
        for r in range(i, n):
            if abs(a[r][i]) > abs(a[pivot][i]):
                pivot = r
        if abs(a[pivot][i]) < 1e-12:
            return 0.0
        if pivot != i:
            a[i], a[pivot] = a[pivot], a[i]
            det *= -1
        det *= a[i][i]  #искл ниже по стлб
        for r in range(i+1, n):
            factor = a[r][i] / a[i][i]
            for c in range(i+1, n):
                a[r][c] -= factor * a[i][c]
    return det

@app.route('/')
def index():
    try:
        n = int(request.args.get('n', 3))
    except ValueError:
        n = 3
    if n < 1:
        n = 1
    if n > 10:
        n = 10  # чек если не алё дальше
    result = request.args.get('result')
    return render_template('index.html', n=n, result=result)

@app.route('/compute', methods=['POST'])
def compute():
    try:
        n = int(request.form.get('size', 3))
    except ValueError:
        n = 3
    matrix = []
    error = None
    try:
        for i in range(n):
            row = []
            for j in range(n):
                val = request.form.get(f'cell-{i}-{j}', '').strip()
                if val == '':
                    row.append(0.0)
                else:
                    row.append(float(val.replace(',', '.')))
            matrix.append(row)
        det = determinant(matrix)   # форматрир
        if abs(det - round(det)) < 1e-9:
            det_str = str(int(round(det)))
        else:
            det_str = str(det)
    except Exception as e:
        det_str = f'Ошибка при разборе входных данных: {e}'
    return redirect(url_for('index', n=n, result=det_str))

if __name__ == '__main__':
    app.run(debug=True)
