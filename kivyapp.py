from kivy.app import App
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.label import Label
import os
from Audio_to_Transcript import Audio_to_Text, WAV_Converter
from textwrap import TextWrapper


class test():
    def y():
        f = 12
        g = 14
        e = f + g
        return e

# class LoadDialog(FloatLayout):
#     load = ObjectProperty(None)
#     cancel = ObjectProperty(None)



# class Root(FloatLayout):
#     loadfile = ObjectProperty(None)
#     def dismiss_popup(self):
#         self._popup.dismiss()

#     def show_load(self):
#         content = LoadDialog(load=self.load, cancel=self.dismiss_popup)
#         self._popup = Popup(title="Load file", content=content,
#                             size_hint=(0.9, 0.9))
#         self._popup.open()
#     def load(self, path, filename):
#         WAV = WAV_Converter
#         with open(os.path.join(path, filename[0])) as stream:
#             WAV.input_file = stream.read()

class testapp(FloatLayout, test,TextWrapper):
    """A Python Kivy class that displays the transcript gained from 'Audio_to_Transcript.py' in a seperate window.
    """
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        AtT = Audio_to_Text()
        AtT.prep_model()
        AtT.audio_to_text_output()
        result = AtT.output_transcript()
        # self.results = ([AT])
        self.label = Label(text=str("\n".join(result)))
        self.label.bind(width=lambda *x: self.label.setter('text_size')(self.label, (self.label.width, None)))
        self.label.bind(texture_size=lambda *x: self.label.setter('height')(self.label, self.label.texture_size[1]))
        self.add_widget(self.label)
        self.result = result
        self.text_transcript()
        
    def text_transcript(self):
        # wrap = TextWrapper.wrap
        # text_transcribe = wrap(str("\n".join(self.result)))
        with open("transcript.txt", "w") as f:
            f.write(str("\n".join(self.result)))


        

class MainApp(App):
    def build(self):
        # Factory.register('Root', cls=Root)
        # Factory.register('LoadDialog', cls=LoadDialog)
        return testapp()



if __name__ == '__main__':
    MainApp().run()