from Patterns.Singleton.singleton import Singleton
from Patterns.FactoryMethod.factory_method import FileLoggerFactory, ConsoleLoggerFactory
from Patterns.AbstractFactory.abstract_factory import Application, WindowsFactory, MacFactory
from Patterns.Builder.builder import PizzaDirector, HawaiianPizzaBuilder

def test_singleton():
    print("=== Singleton ===")
    s1 = Singleton()
    s2 = Singleton()
    print(f"Instances same: {s1 is s2}")

def test_factory_method():
    print("\n=== Factory Method ===")
    file_factory = FileLoggerFactory()
    console_factory = ConsoleLoggerFactory()
    
    print(f"File: {file_factory.log_message('test')}")
    print(f"Console: {console_factory.log_message('test')}")

def test_abstract_factory():
    print("\n=== Abstract Factory ===")
    windows_app = Application(WindowsFactory())
    mac_app = Application(MacFactory())
    
    print("Windows:")
    for result in windows_app.paint():
        print(f"  {result}")
    
    print("Mac:")
    for result in mac_app.paint():
        print(f"  {result}")

def test_builder():
    print("\n=== Builder ===")
    builder = HawaiianPizzaBuilder()
    director = PizzaDirector(builder)
    
    director.construct_pizza()
    pizza = builder.get_result()
    
    print(f"Pizza: {pizza}")

if __name__ == "__main__":
    test_singleton()
    test_factory_method()
    test_abstract_factory()
    test_builder()
    print("All tests passed!")
