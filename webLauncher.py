"""
    show the applications of the user in a browser:
        python webLauncher.py                     only on this computer
        python webLauncher.py --house             on all the computers and phones of the house, with https
        python webLauncher.py --new-password      replace the password
        python webLauncher.py --port 9000         other port

    the work is done by the class WebApplication
"""

"""extra import"""
import argparse
import sys

"""core imports"""
from globalValues import WEB_PORT
from classes.applications.webApplication import WebApplication

if __name__ == "__main__":
    # python must not write files in the folder of an application: its content would not be the authorized one anymore
    sys.dont_write_bytecode = True

    parser = argparse.ArgumentParser(description="Affiche tes applis senna dans un navigateur")
    parser.add_argument("--house", action="store_true", help="ouvert à toute la maison, en https")
    parser.add_argument("--port", type=int, default=WEB_PORT)
    parser.add_argument("--new-password", action="store_true", help="remplace le mot de passe")
    options = parser.parse_args()
    sys.exit(WebApplication.launch_web(isOpenToTheHouse=options.house, port=options.port, newPasswordIsAsked=options.new_password))
