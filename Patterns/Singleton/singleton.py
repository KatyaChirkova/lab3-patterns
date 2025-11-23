class Singleton:
    _instance = None
    
    def _new_(cls):
        if cls._instance is None:
            cls._instance = super()._new_(cls)
        return cls._instance
    
    def some_method(self):
        return "Some method result"
