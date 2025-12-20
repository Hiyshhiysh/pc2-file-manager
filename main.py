import webview
import threading
from app import app
from settings import settings

print("once i beg")

def main():

    # server setup

    def start_server():
        app.run(threaded = True)

    # webview setup

    server = threading.Thread(target=start_server, daemon=True)    
    window = webview.create_window(
        title="Planet Coaster 2 File Manager",
        url="http://127.0.0.1:5000"
    )

    def create_file_dialog():
        selected = window.create_file_dialog(webview.FileDialog.OPEN)
        return selected and next(iter(selected))

    window.expose(create_file_dialog)

    # GO! GO! GO!
    
    server.start()
    webview.start(debug=True)

if __name__ == "__main__":
    main()