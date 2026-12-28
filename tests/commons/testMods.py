"""
    mods used by the tests: each test has its own folder of mods and its own file of authorizations

        SIMPLE_CODE: mod which writes a message in its log when it is enabled and disabled
        CLASS_CODE: mod which adds the event RainDetected
        FAILING_CODE: mod which crashes in on_enable

    TestedModManager: manager which keeps its events
    ModTests: class mother of the tests which use real mods
"""

"""extra import"""
import json
import os
import sys
import tempfile

"""core imports"""
from globalValues import *
from classes.mods.mod import Mod
from classes.mods.modManager import ModManager
from classes.tools.modTools.modTool import ModFileLoader, ModTool

SIMPLE_CODE = """
from classes.mods.mod import Mod

class TestedMod(Mod):
    def on_enable(self):
        self.write_log("hello")

    def on_disable(self):
        self.write_log("goodbye")

    def divide(self, number):
        return 10 / number
"""

CLASS_CODE = """
from classes.events.event import Event
from classes.mods.mod import Mod

class RainDetected(Event):
    pass

class TestedMod(Mod):
    def on_enable(self):
        self.register_class(RainDetected)
"""

FAILING_CODE = """
from classes.mods.mod import Mod

class TestedMod(Mod):
    def on_enable(self):
        raise RuntimeError("test crash")

    def on_disable(self):
        self.write_log("goodbye")
"""

class TestedModManager(ModManager):
    """
        manager which keeps its events, for the tests
    """
    # pytest must not take this class for a test
    __test__ = False

    def on_event(self, event):
        if hasattr(self, "events") == False:
            self.events = []
        self.events.append(event)

    def read_events(self):
        """
            method used for get the new events, then forget them

                return:
                    list of tuple (name of the class of the event, name of the mod)
        """
        events = getattr(self, "events", [])
        self.events = []

        return [(type(event).__name__, event.targetModName) for event in events]

class ModTests:
    """
        class mother of the tests of the mods
    """

    def setUp(self):
        # realpath: on macOS and Windows, the path of the temporary folder can be a link or a short name
        temporaryFolder = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        self.addCleanup(temporaryFolder.cleanup)
        self.directory = os.path.realpath(temporaryFolder.name)
        self.modsDirectory = os.path.join(self.directory, "mods")
        os.mkdir(self.modsDirectory)

        # the authorizations of the user of the computer are never modified by the tests
        self.addCleanup(ModTool.set_authorizations_path, ModTool.authorizationsPath)
        ModTool.set_authorizations_path(os.path.join(self.directory, "user", "authorizations.json"))
        self.addCleanup(self.forget_mods)

    def forget_mods(self):
        """
            method used for forget the code of all the mods loaded by the test
        """
        for name in list(sys.modules):
            if name.startswith(MOD_MODULE_PREFIX):
                del sys.modules[name]

        ModFileLoader.authorizedMods.clear()

        if ModFileLoader in sys.meta_path:
            sys.meta_path.remove(ModFileLoader)

    def create_folder(self, name: str = "weather", code: str = SIMPLE_CODE, **sheet):
        """
            method used for create the folder of a mod

                return:
                    str (path of the folder)
        """
        path = os.path.join(self.modsDirectory, name)
        os.mkdir(path)
        self.write_file(os.path.join(path, MOD_SHEET_FILE_NAME), json.dumps({"name": name} | sheet))
        self.write_file(os.path.join(path, BASIC_MOD_START_FILE), code)

        return path

    def write_file(self, path: str, content: str):
        """
            method used for write a file
        """
        with open(path, "w", encoding="utf-8") as writtenFile:
            writtenFile.write(content)

    def authorize_folder(self, path: str):
        """
            method used for authorize the current content of a mod
        """
        assert ModTool.authorize_mod(path, ModTool.get_mod_checksum(path)) == True

    def create_manager(self, *names, **values):
        """
            method used for create a manager which knows the mods of the test, the named ones are authorized

                return:
                    TestedModManager
        """
        manager = TestedModManager(modsDirectory=self.modsDirectory, readOnly=False, **values)
        manager.find_mods()

        for name in names:
            assert manager.get_mod(name).authorize() == True

        manager.read_events()

        return manager

    def read_log(self, path: str):
        """
            method used for read the log of a mod

                return:
                    str ("" if there is no log)
        """
        content = ""
        logPath = os.path.join(path, APPLICATION_DATA_FOLDER_NAME, MOD_LOG_FILE_NAME)

        if os.path.exists(logPath):
            with open(logPath, encoding="utf-8") as logFile:
                content = logFile.read()

        return content
