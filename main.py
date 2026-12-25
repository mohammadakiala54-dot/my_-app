import os
import threading
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.filechooser import FileChooserListView
from kivy.clock import Clock
from kivy.utils import platform
import effects

class FunimateApp(App):
    def build(self):
        if platform == 'android':
            from android.permissions import request_permissions, Permission
            request_permissions([
                Permission.READ_EXTERNAL_STORAGE,
                Permission.WRITE_EXTERNAL_STORAGE,
                Permission.READ_MEDIA_VIDEO
            ])

        self.selected_video = ""
        layout = BoxLayout(orientation='vertical', padding=15, spacing=10)

        self.status_label = Label(
            text="Funimate 12.0 - Dev: Ghadab Ibn Houran\nSelect a video from your storage:",
            size_hint=(1, 0.15),
            halign="center"
        )
        layout.add_widget(self.status_label)

        start_path = "/storage/emulated/0" if os.path.exists("/storage/emulated/0") else os.path.expanduser("~")
        self.file_chooser = FileChooserListView(
            path=start_path,
            filters=["*.mp4", "*.mov", "*.mkv"],
            size_hint=(1, 0.6)
        )
        self.file_chooser.bind(selection=self.on_select)
        layout.add_widget(self.file_chooser)

        btn_layout = BoxLayout(orientation='horizontal', size_hint=(1, 0.15), spacing=10)
        
        btn_shake = Button(text="Shake + Flash", background_color=(0.1, 0.6, 0.9, 1))
        btn_shake.bind(on_press=lambda x: self.process_video("shake"))
        
        btn_zoom = Button(text="Zoom Pulse", background_color=(0.2, 0.4, 0.8, 1))
        btn_zoom.bind(on_press=lambda x: self.process_video("zoom"))

        btn_layout.add_widget(btn_shake)
        btn_layout.add_widget(btn_zoom)
        layout.add_widget(btn_layout)

        return layout

    def on_select(self, instance, selection):
        if selection:
            self.selected_video = selection[0]
            self.status_label.text = f"Selected:\n{os.path.basename(self.selected_video)}"

    def process_video(self, effect_type):
        if not self.selected_video:
            self.status_label.text = "Please select a video first!"
            return
        self.status_label.text = "Processing video... Please wait"
        threading.Thread(target=self._run_ffmpeg, args=(effect_type,), daemon=True).start()

    def _run_ffmpeg(self, effect_type):
        out_dir = "/storage/emulated/0/Movies" if os.path.exists("/storage/emulated/0/Movies") else os.path.expanduser("~")
        out_path = os.path.join(out_dir, f"funimate_edit_{effect_type}.mp4")
        try:
            if effect_type == "shake":
                effects.apply_shake_flash(self.selected_video, out_path)
            else:
                effects.apply_zoom_pulse(self.selected_video, out_path)
            Clock.schedule_once(lambda dt: self.update_status(f"Done! Saved to:\n{out_path}"))
        except Exception as e:
            Clock.schedule_once(lambda dt: self.update_status(f"Error:\n{str(e)}"))

    def update_status(self, text):
        self.status_label.text = text

if __name__ == "__main__":
    FunimateApp().run()
