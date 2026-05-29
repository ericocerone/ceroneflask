from flask import Flask

app = Flask(__name__)

@app.route('/')
def hello():
    return """
    <html>
        <head><title>Cero Web App</title></head>
        <body style="font-family: Arial, sans-serif; text-align: center; margin-top: 50px;">
            <h1>🚀 Hello, Heroku!</h1>
            <p>O deploy via GitHub está funcionando perfeitamente.</p>
        </body>
    </html>
    """

if __name__ == '__main__':
    # O Heroku injeta a porta dinamicamente, então precisamos puxá-la do ambiente
    import os
    port = int(os.environ.get("PORT", 8080))
    app.run(host='0.0.0.0', port=port)