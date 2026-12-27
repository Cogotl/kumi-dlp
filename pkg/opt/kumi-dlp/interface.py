import webview, threading
if __name__ == '__main__':
    webview.create_window('Kumi-dlp', 'index.html')
    webview.start(http_server=True)
