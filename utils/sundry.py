import os

def join_path(file_path: str, path: str) -> str:
    return os.path.join(os.path.dirname(os.path.abspath(file_path)), path)

def get_class_vars(cls):
    return {
        name: value for name, value in vars(cls).items() 
        if not name.startswith('_')
        and not isinstance(value, classmethod)
        and not callable(value)
    }