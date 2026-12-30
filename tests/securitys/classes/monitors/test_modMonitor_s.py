"""extra import"""
import os
import threading
import unittest

"""core imports"""
from classes.events.errors.error import Error
from classes.monitors.modMonitor import *
from tests.commons.testHelpers.testMods import *

# mod which would leave a trace if its code was executed
TRACE_CODE = """
import os
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "trace.txt"), "w").close()
"""

# mod whose error contains a secret
SECRET_CODE = """
from classes.mods.mod import Mod

class TestedMod(Mod):
    def on_enable(self):
        raise RuntimeError("jeton-secret")
"""

class Test_modMonitor_s(ModTests, unittest.TestCase):
    """
        security testing class of the ModMonitor

            heritage:
                ModTests

            test scenarios:
                1. The code of a mod is never executed by the monitor, authorized or not
                2. A crash never leads to another start
                3. The text of an error, the folder and the description of a mod are never in the log or the events
                4. Mods enabled, disabled and authorized by several threads during the checks
    """

    def setUp(self):
        ModTests.setUp(self)
        self.events = []
        self.manager = self.create_manager()
        self.monitor = ModMonitor(monitorInterval=0.01, logFilePath=os.path.join(self.directory, "monitor.log"), readOnly=False)
        self.monitor.on_event = self.events.append
        assert self.monitor.set_mod_manager(self.manager) == True
        self.addCleanup(self.monitor.stop)

    def test_security_code_never_executed(self):
        firstPath = self.create_folder("first", TRACE_CODE)
        secondPath = self.create_folder("second", TRACE_CODE)
        self.authorize_folder(secondPath)

        for number in range(3):
            self.monitor.check()
        for path in (firstPath, secondPath):
            assert os.path.exists(os.path.join(path, "trace.txt")) == False
        assert self.manager.enabledModsNames == []

    def test_security_crashed_mod(self):
        self.authorize_folder(self.create_folder("weather", FAILING_CODE))
        self.monitor.check()
        assert self.manager.enable_mod("weather") == False
        self.manager.read_events()

        for number in range(5):
            assert self.monitor.check() == False
        assert self.manager.read_events() == []
        assert len(self.events) == 1

    def test_security_private_informations(self):
        path = self.create_folder("weather", SECRET_CODE, description="valeur-secrete")
        self.monitor.check()
        self.authorize_folder(path)
        self.manager.enable_mod("weather")
        self.monitor.check()
        self.write_file(os.path.join(path, "other.py"), "jeton-secret")
        self.monitor.check()

        assert [type(event) for event in self.events] == [ModDiscovered, ModCrashed, ModFilesChanged]
        with open(self.monitor.logFilePath, encoding=BYTES_ENCODING) as logFile:
            exported = [logFile.read(), *[event.to_json() for event in self.events], *[str(event) for event in self.events]]
        for text in exported:
            for secret in ("valeur-secrete", "jeton-secret", self.directory):
                assert secret not in text

    def test_security_several_threads(self):
        names = ["first", "second", "third"]
        errors = []

        for name in names:
            self.authorize_folder(self.create_folder(name))
        assert self.monitor.check() == True

        def use_mod(name: str):
            try:
                for number in range(10):
                    assert self.manager.enable_mod(name) == True
                    assert self.manager.get_unauthorized_mods() == []
                    assert self.manager.get_enable_errors(name) == []
                    assert self.manager.disable_mod(name) == True
                    assert self.manager.authorize_mod(name) == True
                    assert self.monitor.get_unauthorized_mods() == []
            except Exception as error:
                errors.append(error)

        assert self.monitor.start() == True
        threads = [threading.Thread(target=use_mod, args=(name,), daemon=True) for name in names]
        for thread in threads:
            thread.start()
        for thread in threads:
            thread.join(60)

        assert [thread for thread in threads if thread.is_alive()] == []
        assert errors == []
        assert self.monitor.stop() == True
        assert [event for event in self.events if isinstance(event, Error)] == []
