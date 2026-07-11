import tkinter as tk
from tkinter import scrolledtext, messagebox
import threading
import pyttsx3
from chatbotAI import chatbot
from video_fx import *
import os
from datetime import datetime

class Yoyo9696App:
    def __init__(self, root):
        self.root = root
        self.root.title("Yoyo9696 Chatbot")
        self.root.geometry("900x700")
        self.root.configure(bg="#1e1e1e")
        
        # Initialize chatbot and TTS
        self.chatbot_engine = chatbot()
        self.engine = pyttsx3.init()
        self.engine.setProperty('rate', 150)
        
        # Create output directories
        self.output_dir = "yoyo_output"
        os.makedirs(self.output_dir, exist_ok=True)
        os.makedirs(os.path.join(self.output_dir, "videos"), exist_ok=True)
        
        self.setup_ui()
        self.add_chatbot_knowledge()
        
    def add_chatbot_knowledge(self):
        """Add knowledge/responses to chatbot"""
        self.chatbot_engine.teach(
            'Hello', 
            ['Hello! I am Yoyo9696 chatbot!', 'Hi there!', 'Hey! Nice to meet you!']
        )
        self.chatbot_engine.teach(
            'What is your name?',
            ['My name is Yoyo9696!', 'I am Yoyo9696']
        )
        self.chatbot_engine.teach(
            'How are you?',
            ['I am doing great! Thanks for asking!', 'Awesome! How about you?']
        )
        self.chatbot_engine.teach(
            'What can you do?',
            ['I can chat with you, create videos, save conversations, and more!']
        )
        self.chatbot_engine.teach(
            'Bye',
            ['See you later!', 'Goodbye!', 'Take care!']
        )
        
    def setup_ui(self):
        """Setup the user interface"""
        
        # Top frame with character
        top_frame = tk.Frame(self.root, bg="#1e1e1e", height=150)
        top_frame.pack(fill=tk.X, padx=10, pady=10)
        
        # Canvas for Yoyo character drawing
        self.canvas = tk.Canvas(top_frame, width=300, height=150, bg="#1e1e1e", 
                               highlightthickness=0)
        self.canvas.pack(side=tk.LEFT, padx=10)
        self.draw_yoyo_character()
        
        # Info frame
        info_frame = tk.Frame(top_frame, bg="#2d2d2d", relief=tk.SUNKEN, bd=2)
        info_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=10)
        
        title = tk.Label(info_frame, text="🤖 Yoyo9696 Chatbot", 
                        font=("Arial", 16, "bold"), bg="#2d2d2d", fg="#00ff00")
        title.pack(pady=5)
        
        self.status_label = tk.Label(info_frame, text="✓ Ready to chat!", 
                                    font=("Arial", 10), bg="#2d2d2d", fg="#00ff00")
        self.status_label.pack(pady=5)
        
        # Chat frame
        chat_frame = tk.Frame(self.root, bg="#1e1e1e")
        chat_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        
        tk.Label(chat_frame, text="📝 Chat History:", font=("Arial", 10, "bold"),
                bg="#1e1e1e", fg="#00ff00").pack(anchor=tk.W)
        
        self.chat_display = scrolledtext.ScrolledText(chat_frame, height=14, width=100,
                                                      bg="#2d2d2d", fg="#00ff00",
                                                      font=("Courier", 9),
                                                      state=tk.DISABLED)
        self.chat_display.pack(fill=tk.BOTH, expand=True, pady=5)
        
        # Input frame
        input_frame = tk.Frame(self.root, bg="#1e1e1e")
        input_frame.pack(fill=tk.X, padx=10, pady=5)
        
        tk.Label(input_frame, text="You:", font=("Arial", 10, "bold"),
                bg="#1e1e1e", fg="#00ff00").pack(anchor=tk.W)
        
        self.user_input = tk.Entry(input_frame, font=("Arial", 10),
                                  bg="#2d2d2d", fg="#00ff00",
                                  insertbackground="#00ff00")
        self.user_input.pack(fill=tk.X, pady=5)
        self.user_input.bind("<Return>", lambda e: self.send_message())
        
        # Buttons frame
        button_frame = tk.Frame(self.root, bg="#1e1e1e")
        button_frame.pack(fill=tk.X, padx=10, pady=5)
        
        tk.Button(button_frame, text="🎤 Send & Speak", 
                 command=self.send_message,
                 bg="#00ff00", fg="#1e1e1e", font=("Arial", 10, "bold"),
                 padx=10, pady=5).pack(side=tk.LEFT, padx=5)
        
        tk.Button(button_frame, text="📤 Send (Silent)", 
                 command=self.send_message_quiet,
                 bg="#0099ff", fg="#1e1e1e", font=("Arial", 10, "bold"),
                 padx=10, pady=5).pack(side=tk.LEFT, padx=5)
        
        tk.Button(button_frame, text="🎬 Create Video", 
                 command=self.create_video,
                 bg="#ff00ff", fg="#ffffff", font=("Arial", 10, "bold"),
                 padx=10, pady=5).pack(side=tk.LEFT, padx=5)
        
        tk.Button(button_frame, text="💾 Save Chat", 
                 command=self.save_chat,
                 bg="#ff6600", fg="#1e1e1e", font=("Arial", 10, "bold"),
                 padx=10, pady=5).pack(side=tk.LEFT, padx=5)
        
        tk.Button(button_frame, text="🗑️ Clear", 
                 command=self.clear_chat,
                 bg="#ff0000", fg="#ffffff", font=("Arial", 10, "bold"),
                 padx=10, pady=5).pack(side=tk.LEFT, padx=5)
    
    def draw_yoyo_character(self):
        """Draw Yoyo9696 character on canvas"""
        canvas = self.canvas
        
        # Head circles (gray)
        canvas.create_oval(30, 20, 130, 120, fill="#808080", width=2, outline="#606060")
        canvas.create_oval(200, 20, 300, 120, fill="#808080", width=2, outline="#606060")
        
        # Eyes (black)
        canvas.create_oval(50, 40, 110, 100, fill="#000000", width=0)
        canvas.create_oval(220, 40, 280, 100, fill="#000000", width=0)
        
        # Eye highlights (white)
        canvas.create_oval(70, 50, 85, 65, fill="#ffffff", width=0)
        canvas.create_oval(240, 50, 255, 65, fill="#ffffff", width=0)
        
        # Pupils (cyan)
        canvas.create_oval(75, 58, 82, 65, fill="#00ffff", width=0)
        canvas.create_oval(245, 58, 252, 65, fill="#00ffff", width=0)
        
        # Nose (magenta)
        canvas.create_rectangle(145, 55, 155, 75, fill="#ff00ff", outline="#ff00ff")
        
        # Top antenna (lime)
        canvas.create_rectangle(135, 5, 145, 25, fill="#ccff00", outline="#ccff00")
        
        # Mouth (red)
        canvas.create_rectangle(120, 80, 180, 95, fill="#ff1493", outline="#ff1493")
        
        # Text
        canvas.create_text(165, 135, text="Yoyo9696", font=("Arial", 12, "bold"), 
                          fill="#00ff00")
    
    def send_message(self):
        """Send and speak response"""
        threading.Thread(target=self._send_message_thread, args=(True,), daemon=True).start()
    
    def send_message_quiet(self):
        """Send silently"""
        threading.Thread(target=self._send_message_thread, args=(False,), daemon=True).start()
    
    def _send_message_thread(self, speak=True):
        """Process message in separate thread"""
        user_text = self.user_input.get().strip()
        
        if not user_text:
            messagebox.showwarning("Empty", "Type something!")
            return
        
        self.update_chat_display(f"You: {user_text}\n")
        self.user_input.delete(0, tk.END)
        self.status_label.config(text="⏳ Yoyo is thinking...")
        self.root.update()
        
        try:
            response = self.chatbot_engine.ask(user_text)
            self.update_chat_display(f"Yoyo9696: {response}\n\n")
        except Exception as e:
            self.update_chat_display(f"Yoyo9696: Sorry, I didn't understand that.\n\n")
            response = "Sorry, I didn't understand that."
        
        self.status_label.config(text="✓ Ready!")
        
        if speak:
            try:
                self.engine.say(response)
                self.engine.runAndWait()
            except:
                pass
    
    def update_chat_display(self, text):
        """Add text to chat display"""
        self.chat_display.config(state=tk.NORMAL)
        self.chat_display.insert(tk.END, text)
        self.chat_display.see(tk.END)
        self.chat_display.config(state=tk.DISABLED)
    
    def create_video(self):
        """Create a video using video-fx"""
        try:
            self.status_label.config(text="🎬 Creating video...")
            self.root.update()
            
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            video_path = os.path.join(self.output_dir, "videos", f"yoyo_{timestamp}.mp4")
            
            # Create a simple video with video-fx
            # Example: You can customize this based on video-fx library capabilities
            self.update_chat_display("🎬 Video creation feature - coming soon!\n")
            
            self.status_label.config(text="✓ Ready!")
            messagebox.showinfo("Video", "Video creation feature is ready to customize!")
        except Exception as e:
            messagebox.showerror("Error", f"Video creation failed: {e}")
            self.status_label.config(text="✓ Ready!")
    
    def save_chat(self):
        """Save chat to file"""
        chat_text = self.chat_display.get(1.0, tk.END)
        
        if not chat_text.strip():
            messagebox.showwarning("Empty", "No chat to save!")
            return
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = os.path.join(self.output_dir, f"chat_{timestamp}.txt")
        
        try:
            with open(filename, 'w', encoding='utf-8') as f:
                f.write("=" * 60 + "\n")
                f.write("       YOYO9696 CHATBOT SESSION\n")
                f.write("=" * 60 + "\n")
                f.write(f"Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
                f.write("=" * 60 + "\n\n")
                f.write(chat_text)
            
            messagebox.showinfo("✅ Saved!", f"Chat saved to:\n{filename}")
            self.update_chat_display(f"[Chat saved to {filename}]\n\n")
        except Exception as e:
            messagebox.showerror("Error", f"Save failed: {e}")
    
    def clear_chat(self):
        """Clear all chat"""
        if messagebox.askyesno("Clear?", "Delete all chat history?"):
            self.chat_display.config(state=tk.NORMAL)
            self.chat_display.delete(1.0, tk.END)
            self.chat_display.config(state=tk.DISABLED)
            self.update_chat_display("Chat cleared!\n\n")

def main():
    root = tk.Tk()
    app = Yoyo9696App(root)
    root.mainloop()

if __name__ == "__main__":
    main()
  


