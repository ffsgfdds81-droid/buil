import os
import sys

from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.progressbar import ProgressBar
from kivy.uix.gridlayout import GridLayout
from kivy.uix.modalview import ModalView
from kivy.properties import StringProperty, BooleanProperty
from kivy.core.window import Window
from kivy.utils import platform
from kivy.storage.jsonstore import JsonStore
from kivy.lang import Builder


class TopBar(BoxLayout):
    pass


class BottomBar(BoxLayout):
    pass


class LoadBar(ProgressBar):
    pass


class WebViewPlaceholder(BoxLayout):
    url = StringProperty('')
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self._webview = None
        
    def create_webview(self):
        if platform == 'android':
            try:
                from android.webview import WebView as AndroidWebView
                self._webview = AndroidWebView()
                self.add_widget(self._webview)
                return True
            except Exception as e:
                print(f"WebView error: {e}")
        return False
    
    def load_url(self, url):
        if self._webview:
            self._webview.load_url(url)


class BrowserLayout(BoxLayout):
    current_url = StringProperty('https://www.google.com')
    loading = BooleanProperty(False)
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.store = JsonStore('browser_data.json')
        self.bookmarks = self.store.get('bookmarks') if self.store.exists('bookmarks') else []
        self.history = self.store.get('history') if self.store.exists('history') else []
        
        Clock.schedule_once(self.init_webview, 1)
    
    def init_webview(self, dt):
        webview = self.ids.webview
        if webview.create_webview():
            self.load_url(self.current_url)
    
    def load_url(self, url):
        if not url:
            return
        url = url.strip()
        if not url.startswith(('http://', 'https://')):
            url = 'https://' + url
        
        self.ids.url_input.text = url
        self.current_url = url
        
        webview = self.ids.webview
        webview.load_url(url)
        
        if url not in self.history:
            self.history.append(url)
            self.save_history()
    
    def go_back(self):
        webview = self.ids.webview
        if hasattr(webview, '_webview') and webview._webview:
            try:
                webview._webview.go_back()
            except:
                pass
    
    def go_forward(self):
        webview = self.ids.webview
        if hasattr(webview, '_webview') and webview._webview:
            try:
                webview._webview.go_forward()
            except:
                pass
    
    def reload(self):
        webview = self.ids.webview
        if hasattr(webview, '_webview') and webview._webview:
            try:
                webview._webview.reload()
            except:
                pass
    
    def go_home(self):
        self.load_url('https://www.google.com')
    
    def add_bookmark(self):
        url = self.current_url
        if url and url not in self.bookmarks:
            self.bookmarks.append(url)
            self.store.put('bookmarks', self.bookmarks)
    
    def show_bookmarks(self):
        view = ModalView(size_hint=(0.9, 0.7))
        
        layout = BoxLayout(orientation='vertical', padding=15, spacing=10)
        
        layout.add_widget(Label(text='Закладки', size_hint_y=None, height=40, bold=True))
        
        if self.bookmarks:
            for bm in self.bookmarks:
                btn = Button(text=bm, size_hint_y=None, height=45,
                            on_press=lambda b: [self.load_url(b.text), view.dismiss()])
                layout.add_widget(btn)
        else:
            layout.add_widget(Label(text='Закладок нет'))
        
        close_btn = Button(text='Закрыть', size_hint_y=None, height=45)
        close_btn.bind(on_press=view.dismiss)
        layout.add_widget(close_btn)
        
        view.add_widget(layout)
        view.open()
    
    def show_history(self):
        view = ModalView(size_hint=(0.9, 0.7))
        
        layout = BoxLayout(orientation='vertical', padding=15, spacing=10)
        
        layout.add_widget(Label(text='История', size_hint_y=None, height=40, bold=True))
        
        hist = list(reversed(self.history[-30:]))
        if hist:
            for h in hist:
                btn = Button(text=h, size_hint_y=None, height=45,
                            on_press=lambda b: [self.load_url(b.text), view.dismiss()])
                layout.add_widget(btn)
        else:
            layout.add_widget(Label(text='История пуста'))
        
        close_btn = Button(text='Закрыть', size_hint_y=None, height=45)
        close_btn.bind(on_press=view.dismiss)
        layout.add_widget(close_btn)
        
        view.add_widget(layout)
        view.open()
    
    def show_menu(self):
        view = ModalView(size_hint=(0.85, 0.6))
        
        layout = GridLayout(cols=1, padding=20, spacing=12)
        
        menu_items = [
            ('Новая вкладка', self.new_tab),
            ('Добавить в закладки', self.add_bookmark),
            ('Закладки', self.show_bookmarks),
            ('История', self.show_history),
            ('Настройки', self.show_settings),
            ('О браузере', self.show_about),
        ]
        
        for text, callback in menu_items:
            btn = Button(text=text, size_hint_y=None, height=50,
                       on_press=lambda b, c=callback: [c(), view.dismiss()])
            layout.add_widget(btn)
        
        view.add_widget(layout)
        view.open()
    
    def new_tab(self):
        self.load_url('https://www.google.com')
    
    def show_settings(self):
        view = ModalView(size_hint=(0.85, 0.5))
        
        layout = BoxLayout(orientation='vertical', padding=20, spacing=15)
        
        layout.add_widget(Label(text='Настройки', size_hint_y=None, height=40, bold=True))
        layout.add_widget(Label(text='Тема: Светлая'))
        layout.add_widget(Label(text='Поиск: Google'))
        
        close_btn = Button(text='Закрыть', size_hint_y=None, height=50)
        close_btn.bind(on_press=view.dismiss)
        layout.add_widget(close_btn)
        
        view.add_widget(layout)
        view.open()
    
    def show_about(self):
        view = ModalView(size_hint=(0.8, 0.45))
        
        layout = BoxLayout(orientation='vertical', padding=25, spacing=15)
        
        layout.add_widget(Label(text='Simple Browser', font_size=24, bold=True))
        layout.add_widget(Label(text='Версия 1.0.0'))
        layout.add_widget(Label(text='Платформа: Kivy'))
        
        close_btn = Button(text='Закрыть', size_hint_y=None, height=50)
        close_btn.bind(on_press=view.dismiss)
        layout.add_widget(close_btn)
        
        view.add_widget(layout)
        view.open()
    
    def save_history(self):
        self.store.put('history', self.history[-100:])


class SimpleBrowserApp(App):
    title = 'Simple Browser'
    
    def build(self):
        Window.softinput_mode = 'pan'
        
        kv_file = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'main.kv')
        if os.path.exists(kv_file):
            Builder.load_file(kv_file)
        
        return BrowserLayout()


if __name__ == '__main__':
    SimpleBrowserApp().run()
