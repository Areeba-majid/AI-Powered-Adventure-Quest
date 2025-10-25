from app.web_interface import app

if __name__ == '__main__':
    print("🎮 Starting AI Adventure Game...")
    print("✨ =========================================")
    print("🚀 Server starting at: http://localhost:5000")
    print("📁 Game features:")
    print("   • 8 different challenge types")
    print("   • Adaptive difficulty")
    print("   • Personality tracking")
    print("   • Beautiful responsive UI")
    print("✨ =========================================")
    print("💡 Tips: Try answers like 'echo', 'jupiter', '4', 'secret'")
    
    # Try to open browser automatically (Windows)
    import webbrowser
    import threading
    import time
    
    def open_browser():
        time.sleep(2)
        webbrowser.open('http://localhost:5000')
    
    browser_thread = threading.Thread(target=open_browser)
    browser_thread.daemon = True
    browser_thread.start()
    
    app.run(debug=True, host='0.0.0.0', port=5000)