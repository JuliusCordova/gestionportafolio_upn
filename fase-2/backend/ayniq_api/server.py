"""Production entrypoint: startup refuses missing audience config."""
from .api import create_app

app = create_app()
