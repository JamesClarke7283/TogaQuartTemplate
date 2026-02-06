"""Toga GUI application using WebView to display Quart web interface."""

import toga


class CounterApp(toga.App):
    """Toga application with WebView displaying the Quart-powered counter."""

    def startup(self):
        """Build and show the main window with WebView."""
        # Create WebView pointing to the Quart web server
        self.webview = toga.WebView(
            url="http://localhost:5000",
            style=toga.style.Pack(flex=1),
        )

        # Create and show main window
        self.main_window = toga.MainWindow(title="Counter")
        self.main_window.content = self.webview
        self.main_window.show()


def create_app() -> CounterApp:
    """Create and return the Toga application instance."""
    return CounterApp(
        formal_name="Counter",
        app_id="org.example.counter",
        app_name="counter",
    )
