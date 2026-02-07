import http.server
import socketserver
import json
import os
import requests
import sys

# Configuration
PORT = 8000
GROQ_API_KEY = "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"  # In a real app, use env vars
RESUME_FILE = "resume_text.txt"

def get_resume_context():
    try:
        if os.path.exists(RESUME_FILE):
            with open(RESUME_FILE, "r", encoding="utf-8") as f:
                return f.read()
    except Exception as e:
        print(f"Error reading resume: {e}")
    return "No resume data available."

SYSTEM_PROMPT = f"""
You are a helpful assistant for a portfolio website.
You are representing Somya Prakash Jena.
Answer questions based ONLY on the following resume context.
If the answer is not in the context, say "I don't have that information, but you can contact Somya directly."
Keep answers concise and professional.

RESUME CONTEXT:
{get_resume_context()}
"""

class ChatRequestHandler(http.server.SimpleHTTPRequestHandler):
    def do_POST(self):
        if self.path == '/api/chat':
            content_length = int(self.headers['Content-Length'])
            post_data = self.rfile.read(content_length)
            
            try:
                data = json.loads(post_data)
                user_message = data.get('message', '')
                
                # Call Groq API
                response = self.call_groq_api(user_message)
                
                self.send_response(200)
                self.send_header('Content-type', 'application/json')
                self.end_headers()
                self.wfile.write(json.dumps({'reply': response}).encode('utf-8'))
            except Exception as e:
                self.send_response(500)
                self.send_header('Content-type', 'application/json')
                self.end_headers()
                self.wfile.write(json.dumps({'error': str(e)}).encode('utf-8'))
        else:
            self.send_error(404)

    def call_groq_api(self, user_message):
        url = "https://api.groq.com/openai/v1/chat/completions"
        headers = {
            "Authorization": f"Bearer {GROQ_API_KEY}",
            "Content-Type": "application/json"
        }
        payload = {
            "model": "llama3-8b-8192",
            "messages": [
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": user_message}
            ],
            "temperature": 0.7
        }
        
        try:
            response = requests.post(url, json=payload, headers=headers)
            response.raise_for_status()
            result = response.json()
            return result['choices'][0]['message']['content']
        except Exception as e:
            return f"Error contacting AI: {str(e)}"

if __name__ == "__main__":
    # Ensure resume text exists or create a dummy one if missing (though we checked earlier)
    if not os.path.exists(RESUME_FILE):
        print("Warning: resume_text.txt not found.")

    with socketserver.TCPServer(("", PORT), ChatRequestHandler) as httpd:
        print(f"Serving at http://localhost:{PORT}")
        print("Press Ctrl+C to stop")
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\nShutting down server...")
            httpd.server_close()
