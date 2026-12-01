import asyncio
import os
import threading
from http.server import HTTPServer, BaseHTTPRequestHandler
from fbchat_muqit import Client, Message

# ===== Railway ke liye health check server =====
class HealthHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b'{"status":"running","bot":"Talha King"}')
    def log_message(self, *args):
        pass

def run_health_server():
    port = int(os.getenv("PORT", 8080))
    server = HTTPServer(("0.0.0.0", port), HealthHandler)
    server.serve_forever()

# ===== Cookies ko env variable se file banayein =====
if os.getenv("FB_COOKIES"):
    with open("cookies.json", "w") as f:
        f.write(os.getenv("FB_COOKIES"))

# ===== Talha King Bot =====
async def main():
    client = Client(cookies_file_path="cookies.json")

    @client.event
    async def on_message(message: Message):
        # Bot khud ke messages ignore kare
        if message.sender_id == client.uid:
            return

        if message.text:
            text = message.text.lower().strip()

            if text in ["hi", "hello", "salam", "assalam"]:
                await client.send_message(
                    "Assalam-o-Alaikum! Main Talha King hoon, aapka family bot. 👑",
                    message.thread_id
                )
            elif text == "ping":
                await client.send_message("Pong! 🏓", message.thread_id)
            elif text == "help":
                await client.send_message(
                    "Commands:\n- hi / hello / salam → Greeting\n- ping → Pong\n- help → Yeh menu",
                    message.thread_id
                )

    print("👑 Talha King bot start ho raha hai...")
    await client.listen()

# ===== Run =====
if __name__ == "__main__":
    threading.Thread(target=run_health_server, daemon=True).start()
    asyncio.run(main())
