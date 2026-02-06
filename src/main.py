"""Main entry point for the Toga-Quart counter application."""

import asyncio
import threading
from asyncio import Event

from hypercorn.config import Config
from hypercorn.asyncio import serve

from .web import app as quart_app
from .desktop import create_app


def run_web_server():
    """Run the Quart web server with Hypercorn in a separate thread."""
    config = Config()
    config.bind = ["localhost:5000"]
    config.accesslog = "-"  # Log to stdout
    
    # Create new event loop for this thread
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)
    
    # Create a shutdown event that never triggers (daemon thread will exit with main)
    shutdown_event = Event()
    
    try:
        # Pass shutdown_trigger to avoid signal handler registration
        loop.run_until_complete(
            serve(quart_app, config, shutdown_trigger=shutdown_event.wait)
        )
    finally:
        loop.close()


def main():
    """Main entry point - starts web server and Toga GUI."""
    # Start web server in background thread
    web_thread = threading.Thread(target=run_web_server, daemon=True)
    web_thread.start()
    
    # Give the server a moment to start
    import time
    time.sleep(0.5)
    
    print("Web server started at http://localhost:5000")
    print("Starting Toga GUI...")
    
    # Run Toga app in main thread (required for GUI)
    toga_app = create_app()
    toga_app.main_loop()


if __name__ == "__main__":
    main()
