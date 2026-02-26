import logging

logging.basicConfig(level=logging.DEBUG, format='%(asctime)s: %(levelname)s [%(filename)s:%(lineno)s] %(message)s',
                datefmt='%I:%M:%S %p',
handlers=[
    logging.FileHandler('logs/capa_datos.log'),
    logging.StreamHandler()
])
logger=logging.getLogger(__name__)