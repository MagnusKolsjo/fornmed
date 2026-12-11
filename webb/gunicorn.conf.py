"""Gunicorn för fornmed.se. Körs bakom nginx på en unix-socket.

Lokalt kan produktionsvägen provas med en TCP-adress:
    WEBB_BIND=127.0.0.1:8425 gunicorn -c gunicorn.conf.py
"""
import os

wsgi_app = "fornmedwebb.wsgi:application"
bind = os.environ.get("WEBB_BIND", "unix:/run/fornmed-webb/fornmed-webb.sock")
# En förfrågan väntar mest på söktjänsten och databasen och använder lite
# processor. Trådar låter flera förfrågningar vänta samtidigt utan att varje
# kostar en egen process, så att en långsam sökning inte håller uppe källor
# och register. nginx begränsar hur många av trådarna som får söka samtidigt.
workers = int(os.environ.get("WEBB_WORKERS", 2))
worker_class = "gthread"
threads = int(os.environ.get("WEBB_TRADAR", 8))
timeout = 60
accesslog = "-"
errorlog = "-"
