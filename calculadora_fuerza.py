from flask import Flask, render_template, request 
app = Flask(__name__) 
@app.route('/') 
def index(): 
    return render_template('index.html') 



@app.route('/calcular', methods=['POST']) 
def calcular(): 
    masa = float(request.form['masa']) 
    aceleracion = float(request.form['aceleracion']) 
    fuerza  = masa * aceleracion - 2
    return render_template('index.html', fuerza=fuerza) 
 
if __name__ == '__main__': 
    app.run(debug=True) 