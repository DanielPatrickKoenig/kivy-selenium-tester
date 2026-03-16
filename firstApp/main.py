from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from selenium import webdriver
from Screenshot import Screenshot

class MainBoxLayout(BoxLayout):
    def capture_page (self, url, file_name="page.png"):

        driver = webdriver.Chrome()  # Opens the Chrome browser
        driver.get(url) # Navigates to a URL

        Screenshot(driver).capture_full_page(output_path=file_name)

        driver.quit() # Closes the browser
    

    def GetScreenshot(self):
        TextInput = self.ids.input1
        InputText = TextInput.text
        self.capture_page(url=InputText)



class FirstApp(App):
    def build(self):
        return MainBoxLayout()
    pass

if __name__ == "__main__":
    FirstApp().run()