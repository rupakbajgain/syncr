import tornado.ioloop
import tornado.web
from streamlitclone import StreamlitClone
from nodemanager import NodeManager
import importlib.util
import sys

st = StreamlitClone()
nm = NodeManager()

async def exec_async_main(scope):
    spec = importlib.util.spec_from_file_location("main", "src/main.py")
    main_module = importlib.util.module_from_spec(spec)
    sys.modules["main"] = main_module
    spec.loader.exec_module(main_module)
    await main_module.main(scope["st"], scope["nm"])

class MainHandler(tornado.web.RequestHandler):
    async def get(self):
        await self.render_form({})

    async def post(self):
        form_data = {k: self.get_body_argument(k) for k in self.request.body_arguments}
        await self.render_form(form_data)

    async def render_form(self, form_data):
        global st, nm
        st = StreamlitClone(form_data=form_data)
        nm.reset()
        st.reset()
        scope = {"st": st, "nm": nm}
        await exec_async_main(scope)
        self.write(f"<html><body>{st.render()}</body></html>")

def make_app():
    return tornado.web.Application([
        (r"/", MainHandler),
        (r"/screenshot/(.*)", ScreenshotHandler),
        (r"/static/(.*)", tornado.web.StaticFileHandler, {"path": "static"}),
    ], debug=True)

class ScreenshotHandler(tornado.web.RequestHandler):
    def get(self, image_id):
        img = st.memory_images.get(image_id)
        if not img:
            self.set_status(404)
            self.write("Image not found")
            return
        img.seek(0)
        self.set_header("Content-Type", "image/png")
        self.write(img.read())

if __name__ == "__main__":
    app = make_app()
    app.listen(5000)
    print("🚀 Tornado server running at http://localhost:5000")
    tornado.ioloop.IOLoop.current().start()
