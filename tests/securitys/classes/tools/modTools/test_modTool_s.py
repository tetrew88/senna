"""extra import"""
import importlib.util
import json
import os
import py_compile
import threading
import unittest

"""core imports"""
from classes.tools.modTools.modTool import *
from tests.commons.testHelpers.testMods import *

class Test_modTool_s(ModTests, unittest.TestCase):
    """
        security testing class of the ModTool

            heritage:
                ModTests

            test scenarios:
                1. A locked tool does not change
                2. The code of a mod is never executed before its authorization
                3. A mod can not contain its own authorization
                4. A link to a file outside of the mod is refused
                5. A file changed after the start of the mod is not imported
                6. The python files of the data folder are not imported
                7. A false compiled file is not executed
                8. The errors of a sheet never contain its values
                9. Several threads authorize mods at the same time: no authorization is lost
    """

    def create_proof(self, code: str = ""):
        """
            method used for create a mod which writes a file if it is executed

                return:
                    tuple (path of the mod, path of the file)
        """
        proof = os.path.join(self.directory, "executed.txt")

        return self.create_folder(code=f"open({proof!r}, 'w').close()\n" + SIMPLE_CODE + code), proof

    def test_security_readonly_bypass_attempts(self):
        lockedTool = ModTool(toolConfig={"safeMode": True})
        checksum = lockedTool.checksum

        for name, value in [("toolName", "forged"), ("toolConfig", {}), ("readOnly", False)]:
            with self.assertRaises(PermissionError):
                setattr(lockedTool, name, value)

        assert lockedTool.update({"toolName": "forged"}) == False
        assert lockedTool.from_dict(ModTool(readOnly=False).to_dict()) == False
        assert lockedTool.checksum == checksum

    def test_security_code_never_executed_before_the_authorization(self):
        path, proof = self.create_proof()
        assert ModTool.find_mods(self.modsDirectory) == [path]
        assert ModTool.read_mod_sheet(path) != {}
        assert ModTool.load_mod_class(path, Mod)["modClass"] is None
        self.authorize_folder(path)
        assert os.path.exists(proof) == False

        # changed after the authorization
        self.write_file(os.path.join(path, "added.py"), "")
        assert ModTool.load_mod_class(path, Mod)["modClass"] is None
        assert os.path.exists(proof) == False

        os.unlink(os.path.join(path, "added.py"))
        assert ModTool.load_mod_class(path, Mod)["modClass"] is not None
        assert os.path.exists(proof) == True

    def test_security_authorization_inside_the_mod(self):
        path = self.create_folder(isAuthorized=True, authorized=True)
        os.mkdir(os.path.join(path, "data"))
        content = json.dumps({path: {"checksum": ModTool.get_mod_checksum(path), "isEnabledAtStart": True}})

        for directory in (os.path.join(path, "data"), self.modsDirectory):
            self.write_file(os.path.join(directory, MOD_AUTHORIZATIONS_FILE_NAME), content)
        assert ModTool.is_mod_authorized(path) == False

    def test_security_links(self):
        outside = os.path.join(self.directory, "outside.py")
        self.write_file(outside, "")
        path = self.create_folder()

        try:
            os.symlink(outside, os.path.join(path, "tool.py"))
        except OSError:
            self.skipTest("Windows refuses the links without the developer mode")

        assert ModTool.get_mod_checksum(path) == ""
        assert ModTool.authorize_mod(path, "") == False

    def test_security_file_changed_after_the_start(self):
        path = self.create_folder(code=SIMPLE_CODE + "\n    def import_late(self):\n        from . import late\n        return late.VALUE\n")
        self.write_file(os.path.join(path, "late.py"), "VALUE = 'authorized'")
        self.authorize_folder(path)
        mod = ModTool.load_mod_class(path, Mod)["modClass"]()

        self.write_file(os.path.join(path, "late.py"), "VALUE = 'changed'")
        with self.assertRaises(ImportError):
            mod.import_late()
        self.write_file(os.path.join(path, "late.py"), "VALUE = 'authorized'")
        assert mod.import_late() == "authorized"

    def test_security_data_folder(self):
        proof = os.path.join(self.directory, "executed.txt")
        path = self.create_folder(code="from .data import tool\n" + SIMPLE_CODE)
        os.mkdir(os.path.join(path, "data"))
        self.write_file(os.path.join(path, "data", "tool.py"), f"open({proof!r}, 'w').close()")
        self.authorize_folder(path)

        assert ModTool.load_mod_class(path, Mod) == {"modClass": None, "errorName": "ModuleNotFoundError"}
        assert os.path.exists(proof) == False

    def test_security_false_compiled_file(self):
        path = self.create_folder()
        source = os.path.join(path, "main.py")
        bad = os.path.join(self.directory, "bad.py")
        self.write_file(bad, "raise RuntimeError('compiled file executed')")

        # unchecked: python would execute this file without comparing it with main.py
        compiled = importlib.util.cache_from_source(source)
        py_compile.compile(bad, compiled, invalidation_mode=py_compile.PycInvalidationMode.UNCHECKED_HASH)
        assert os.path.exists(compiled) == True
        self.authorize_folder(path)
        assert ModTool.load_mod_class(path, Mod)["errorName"] == ""

    def test_security_values_never_in_the_errors(self):
        sheet = {name: "valeur-secrete\n" for name in ("name", "version", "author", "description", "startFile", "sennaVersion", "requiredMods")}
        errors = ModTool.get_sheet_errors(sheet)
        assert len(errors) == 7
        assert "valeur-secrete" not in str(errors)

    def test_security_authorizations_of_several_threads(self):
        paths = [self.create_folder(f"mod{number}") for number in range(8)]
        readyThreads = threading.Barrier(len(paths))
        results = []

        def authorize_several_times(path: str):
            checksum = ModTool.get_mod_checksum(path)
            readyThreads.wait(30)

            for number in range(5):
                results.append(ModTool.authorize_mod(path, checksum))

                # the authorization is never lost, even during the changes of the others
                results.append(ModTool.is_mod_authorized(path))

        threads = [threading.Thread(target=authorize_several_times, args=(path,), daemon=True) for path in paths]
        for thread in threads:
            thread.start()
        for thread in threads:
            thread.join(60)

        assert results == [True] * 80
        assert len(ModTool.read_authorizations()) == len(paths)
