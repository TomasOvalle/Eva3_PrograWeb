from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/ejercicio1Prueba3.html', methods=['GET', 'POST'])
def ejercicio1Prueba3():
    if request.method == 'POST':
        nota1 = float(request.form['nota1'])
        nota2 = float(request.form['nota2'])
        nota3 = float(request.form['nota3'])
        asistencia = float(request.form['asistencia'])
        notas = [nota1, nota2, nota3]
        promedio = sum(notas) / len(notas)

        if promedio >= 40 and asistencia >= 75:
            mensaje = "APROBADO"
        elif promedio < 40 and asistencia < 75:
            mensaje = "REPROBADO"
        return render_template('ejercicio1Prueba3.html', mensaje=mensaje, promedio=promedio)

    return render_template('ejercicio1Prueba3.html')

@app.route('/ejercicio2Prueba3.html', methods=['GET', 'POST'])
def ejercicio2Prueba3():
    if request.method == 'POST':
        nombre1 = request.form['nombre1']
        nombre2 = request.form['nombre2']
        nombre3 = request.form['nombre3']

        texto1 = nombre1
        letras1 = []
        for letra1 in texto1:
            letras1.append(letra1)

        texto2 = nombre2
        letras2 = []
        for letra2 in texto2:
            letras2.append(letra2)

        texto3 = nombre3
        letras3 = []
        for letra3 in texto3:
            letras3.append(letra3)

        if len(letras1) > len(letras2) and len(letras1) > len(letras3):
            mensaje = f'El nombre con mayor cantidad de caracteres es: {nombre1}'
            mensaje1 = f'El nombre tiene: {len(letras1)} caracteres'
        elif len(letras2) > len(letras1) and len(letras2) > len(letras3):
            mensaje = f'El nombre con mayor cantidad de caracteres es: {nombre2}'
            mensaje1 = f'El nombre tiene: {len(letras2)} caracteres'
        else:
            mensaje = f'El nombre con mayor cantidad de caracteres es: {nombre3}'
            mensaje1 = f'El nombre tiene: {len(letras3)} caracteres'
        return render_template('ejercicio2Prueba3.html', mensaje=mensaje, mensaje1=mensaje1)

    return render_template('ejercicio2Prueba3.html')




if __name__ == '__main__':
    app.run(debug=True)