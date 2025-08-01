from io import BytesIO


class StreamlitClone:
    def __init__(self, form_data=None):
        self.components = []
        self.page_title = "Web App"
        self.memory_images = {}
        self.form_data = form_data or {}

    def reset(self):
        self.components = []

    def title(self, text):
        self.components.append(f"<h1>{text}</h1>")

    def text_input(self, label, key=None):
        key = key or label
        value = self.form_data.get(key, "")
        self.components.append(f'''
            <label>{label}</label><br>
            <input type="text" name="{key}" value="{value}"><br><br>
        ''')
        return value

    def write(self, text):
        self.components.append(f"<p>{text}</p>")

    def render(self):
        form = f"<title>{self.page_title}</title>"
        form = form+"<form method='POST'>" + "".join(self.components) + "<input type='submit' value='Run'></form>"
        return form

    def save_image(self,id,img):
        buf = BytesIO()
        buf.write(img)
        self.memory_images[id] = buf
