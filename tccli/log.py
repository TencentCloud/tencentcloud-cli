import logging
import logging.handlers
import os

from tccli.config_path import get_tccli_home


def init(name):
    logdir = os.path.join(get_tccli_home(), 'log')
    if not os.path.exists(logdir):
        os.makedirs(logdir)
    fn = os.path.join(logdir, "tccli.log")
    FMT = '[%(asctime)s] [%(process)d] [%(name)s] [%(levelname)s] %(message)s'
    mb = 1024 * 1024
    handler = logging.handlers.RotatingFileHandler(fn, maxBytes=10*mb, backupCount=10)
    handler.setFormatter(logging.Formatter(FMT))
    log = logging.getLogger(name)
    log.setLevel(logging.INFO)
    log.addHandler(handler)
    return log
