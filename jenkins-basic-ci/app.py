from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <html>
        <head>
            <title>Madhura Aher - Portfolio</title>
            <style>
                body {
                    font-family: Arial, sans-serif;
                    background-color: #eef2f3;
                    color: #333;
                    text-align: center;
                    padding: 60px;
                }
                h1 {
                    color: #1F618D;
                }
                .container {
                    background: white;
                    padding: 35px;
                    margin: auto;
                    width: 60%;
                    border-radius: 15px;
                    box-shadow: 0 6px 10px rgba(0,0,0,0.2);
                }
                p {
                    font-size: 18px;
                    line-height: 1.6;
                }
                .footer {
                    margin-top: 30px;
                    font-size: 14px;
                    color: gray;
                }
                .highlight {
                    color: #117A65;
                    font-weight: bold;
                }
            </style>
        </head>
        <body>
            <div class="container">
                <h1>Madhura Aher</h1>
                <h2 class="highlight">Aspiring DevOps Engineer </h2>
                <p>Hello! Welcome to my portfolio site.</p>
                <p>This web application demonstrates an automated deployment pipeline using <b>Jenkins CI/CD</b> and <b>Docker</b>.</p>
                <p>Every time I push code to GitHub, Jenkins automatically builds, tests, and deploys this containerized app.</p>
                <div class="footer">
                    <p>Deployed on Port: 5002 | Powered by Jenkins CI/CD Pipeline</p>
                </div>
            </div>
        </body>
    </html>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5002)
