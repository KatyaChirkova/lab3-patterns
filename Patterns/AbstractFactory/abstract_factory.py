from abc import ABC, abstractmethod

class Button(ABC):
    @abstractmethod
    def paint(self):
        pass

class WindowsButton(Button):
    def paint(self):
        return "You have created a Windows button."

class MacButton(Button):
    def paint(self):
        return "You have created a Mac button."

class Checkbox(ABC):
    @abstractmethod
    def paint(self):
        pass

class WindowsCheckbox(Checkbox):
    def paint(self):
        return "You have created a Windows checkbox."

class MacCheckbox(Checkbox):
    def paint(self):
        return "You have created a Mac checkbox."

class GUIFactory(ABC):
    @abstractmethod
    def create_button(self):
        pass
    
    @abstractmethod
    def create_checkbox(self):
        pass

class WindowsFactory(GUIFactory):
    def create_button(self):
        return WindowsButton()
    
    def create_checkbox(self):
        return WindowsCheckbox()

class MacFactory(GUIFactory):
    def create_button(self):
        return MacButton()
    
    def create_checkbox(self):
        return MacCheckbox()

class Application:
    def __init__(self, factory):
        self.button = factory.create_button()
        self.checkbox = factory.create_checkbox()
    
    def paint(self):
        results = []
        results.append(self.button.paint())
        results.append(self.checkbox.paint())
        return results

# Пример использования
if __name__ == "__main__":
    print("=== Windows Application ===")
    app1 = Application(WindowsFactory())
    for result in app1.paint():
        print(result)
    
    print("\n=== Mac Application ===")
    app2 = Application(MacFactory())
    for result in app2.paint():
        print(result)

