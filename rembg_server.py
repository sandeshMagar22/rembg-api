from rembg import remove
from flask import Flask, request, send_file
from io import BytesIO

app = Flask(__name__)

@app.route("/remove_bg", methods=["POST"])
def remove_bg():
    if "file" not in request.files:
        return {"error": "No file uploaded"}, 400

    file = request.files['file']
    input_bytes = file.read()
    output_bytes = remove(input_bytes)

    return send_file(BytesIO(output_bytes), mimetype='image/png')

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
