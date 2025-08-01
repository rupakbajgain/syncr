from flask import Flask,send_file
from streamlitclone import StreamlitClone
from nodemanager import NodeManager

app = Flask(__name__, static_folder="../static")
st = StreamlitClone()
nm = NodeManager()

@app.route("/", methods=["GET", "POST"])
def index():
    st.reset()
    nm.reset()
    scope = {"st": st, "nm": nm}
    exec(open("src/main.py").read(), scope)
    return f"<html><body>{st.render()}</body></html>"

@app.route('/screenshot/<image_id>')
def serve_image(image_id):
    img = st.memory_images.get(image_id)
    if not img:
        return "Image not found", 404
    img.seek(0)
    return send_file(img, mimetype='image/png')

if __name__ == "__main__":
    app.run(debug=True)
