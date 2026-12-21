# Importação
from flask import Flask, render_template, request, send_from_directory


app = Flask(__name__)

# Resultados do formulário
@app.route('/', methods=['GET','POST'])
def index():
    if request.method == 'POST':
        # obtendo a imagem selecionada
        selected_image = request.form.get('image-selector')

        # Tarefa #2. Recebendo o texto
        texto1 = request.form.get('textTop')
        texto2 = request.form.get('textBottom')
        # Tarefa #3. Recebendo o posicionamento do texto
        ytt = request.form.get('textTop_y')
        ytb = request.form.get('textBottom_y')

        # Tarefa #3. Recebendo a cor do texto
        cor = request.form.get('color-selector')

        return render_template('index.html', 
                               # exibindo a imagem selecionada
                               selected_image=selected_image, 

                               # Tarefa #2. exibindo o texto
                               nome_cima = texto1,
                               nome_baixo = texto2,
                               # Tarefa #3. exibindo a cor 
                               selected_color=cor,
                               
                               # Tarefa #3. exibindo o posicionamento do texto
                               ytt=ytt,
                               ytb=ytb
                               )
    else:
        # exibindo a primeira imagem por padrão
        return render_template(
                                'index.html',
                                selected_image='logo.svg',
                                selected_color='white',
                                posicao_cima=20,
                                posicao_baixo=300
                                
                                    )


@app.route('/static/img/<path:path>')
def serve_images(path):
    return send_from_directory('static/img', path)

app.run(debug=True, port=5001)