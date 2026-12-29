"""
    launch the example of application with a window: python examples/launchHouse.py
    with the example of mod:                        python examples/launchHouse.py spaceship
    (the files of examples are copied in the folder .senna/examples of the user: the application writes its data there)
"""

"""extra import"""
import os
import shutil
import sys

# python finds the classes of senna from the folder above
EXAMPLES_DIRECTORY = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(EXAMPLES_DIRECTORY))

"""core imports"""
from globalValues import GRAPHIC_MODS_FOLDER_NAME
from globalValues import SENNA_USER_FOLDER_NAME
from classes.applications.application import Application
from classes.mods.mod import Mod

def copy_folder(source: str, destination: str):
    """
        method used for replace the old copy of an example

            return:
                None
    """
    shutil.rmtree(destination, ignore_errors=True)
    shutil.copytree(source, destination, ignore=shutil.ignore_patterns("__pycache__"))

def launch(modName: str = "", userDirectory: str = ""):
    """
        method used for copy, authorize and start the example
        (an application of someone else must be shown to the user before its authorization: here, the files are the ones of senna)

            return:
                Application
    """
    if userDirectory == "":
        userDirectory = os.path.join(os.path.expanduser("~"), SENNA_USER_FOLDER_NAME)

    directory = os.path.join(userDirectory, "examples", "house")

    if os.path.exists(directory):
        Application.__init_from_directory__(directory, readOnly=False).stop()

    copy_folder(os.path.join(EXAMPLES_DIRECTORY, "applications", "house"), directory)
    application = Application.__init_from_directory__(directory, readOnly=False)

    if modName != "":
        modDirectory = os.path.join(application.get_data_path(GRAPHIC_MODS_FOLDER_NAME), modName)
        copy_folder(os.path.join(EXAMPLES_DIRECTORY, "mods", modName), modDirectory)
        Mod.__init_from_directory__(modDirectory, readOnly=False).authorize()

    application.authorize()
    application.start()

    return application

if __name__ == "__main__":
    startedApplication = launch(*sys.argv[1:2])
    print("application started, its messages are in", startedApplication.get_data_path("application.log"))
