"""extra import"""
import os
import subprocess
import sys
import threading
import unittest

"""core imports"""
from classes.mods.modManager import *
from tests.commons.testHelpers.testMods import *

# program of senna with one manager, executed by the tests in another program
PROGRAM = """
import sys
from classes.mods.modManager import ModManager
from classes.tools.modTools.modTool import ModTool

ModTool.set_authorizations_path(sys.argv[2])
manager = ModManager(modsDirectory=sys.argv[1], readOnly=False)
manager.find_mods()
print(manager.enable_mods())
"""

class Test_modManager_s(ModTests, unittest.TestCase):
    """
        security testing class of the ModManager

            heritage:
                ModTests

            test scenarios:
                1. A mod is never executed without the authorization of the user, or if it is changed
                2. A bad mod never disturbs senna
                3. A mod which stops the whole program is not enabled at the next start
                4. The text of an error is only in the log of the mod
                5. A mod which requires another one can not enable it without authorization
                6. A mod can not take the name of another one
                7. Two threads enable the same mod: it is enabled only one time
    """

    def test_security_without_authorization(self):
        proof = os.path.join(self.directory, "executed.txt")
        path = self.create_folder(code=f"open({proof!r}, 'w').close()\n" + SIMPLE_CODE)
        manager = self.create_manager()
        assert (manager.enable_mod("weather"), manager.enable_mods()) == (False, [])

        assert manager.authorize_mod("weather") == True
        self.write_file(os.path.join(path, "added.py"), "")
        assert (manager.enable_mod("weather"), manager.enable_mods()) == (False, [])
        assert manager.authorize_mod("weather") == False
        assert os.path.exists(proof) == False

    def test_security_bad_mods(self):
        header = "from classes.mods.mod import Mod\nclass TestedMod(Mod):\n    def on_enable(self):\n        "
        codes = ["bad code", "raise SystemExit(5)", "raise BaseException('bad')", header + "exit()", header + "self.on_enable()", header + "del self._readOnly\n        1 / 0"]

        for number, code in enumerate(codes):
            self.create_folder(f"bad{number}", code)
        self.create_folder("weather")
        manager = self.create_manager("weather", *[f"bad{number}" for number in range(len(codes))])
        assert manager.enable_mods() == ["weather"]
        assert [name for name, modName in manager.read_events()] == ["ModCrashed"] * len(codes) + ["ModEnabled"]

    def test_security_mod_which_stops_the_program(self):
        self.create_folder("bad", "import os\nos._exit(9)")
        self.create_folder("weather")
        self.create_manager("bad", "weather")
        program = os.path.join(self.directory, "program.py")
        self.write_file(program, PROGRAM)
        coreFolder = os.path.dirname(os.path.dirname(os.path.abspath(sys.modules[MainClass.__module__].__file__)))
        command = [sys.executable, program, self.modsDirectory, ModTool.get_authorizations_path()]
        environment = os.environ | {"PYTHONPATH": coreFolder}

        assert subprocess.run(command, env=environment, timeout=60).returncode == 9
        result = subprocess.run(command, env=environment, timeout=60, capture_output=True, text=True)
        assert (result.returncode, result.stdout.strip()) == (0, "['weather']"), result.stderr

    def test_security_text_of_an_error(self):
        code = SIMPLE_CODE.replace("return 10 / number", "raise ValueError('valeur-secrete')")
        path = self.create_folder(code=code)
        logPath = os.path.join(self.directory, "manager.log")
        manager = self.create_manager("weather", logFilePath=logPath)
        assert manager.enable_mod("weather") == True
        assert manager.call_mod("weather", "divide", 1) is None

        assert "valeur-secrete" in self.read_log(path)
        assert "valeur-secrete" not in manager.events[-1].to_json()
        with open(logPath, encoding="utf-8") as logFile:
            assert "valeur-secrete" not in logFile.read()

    def test_security_required_mod_without_authorization(self):
        proof = os.path.join(self.directory, "executed.txt")
        self.create_folder("hidden", f"open({proof!r}, 'w').close()\n" + SIMPLE_CODE)
        self.create_folder("weather", requiredMods=["hidden"])
        manager = self.create_manager("weather")
        assert (manager.enable_mod("weather"), manager.enable_mods()) == (False, [])
        assert os.path.exists(proof) == False

    def test_security_name_of_another_mod(self):
        path = self.create_folder("weather")
        manager = self.create_manager("weather")
        assert manager.enable_mod("weather") == True

        self.write_file(os.path.join(self.create_folder("another"), "mod.json"), '{"name": "weather"}')
        assert manager.find_mods() == []
        assert manager.get_mod("weather").modDirectory == path
        assert manager.read_events()[-1] == ("FailedRegisterMod", "weather")

    def test_security_two_threads(self):
        path = self.create_folder()
        manager = self.create_manager("weather")
        results = []
        threads = [threading.Thread(target=lambda: results.append(manager.enable_mod("weather"))) for number in range(8)]
        for thread in threads:
            thread.start()
        for thread in threads:
            thread.join()

        assert sorted(results) == [False] * 7 + [True]
        assert self.read_log(path).count("hello") == 1
