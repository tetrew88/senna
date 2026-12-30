"""extra import"""
import os
import sys
import unittest
from pathlib import Path
from unittest import mock

"""core imports"""
from classes.tools.modTools.modTool import *
from tests.commons.commonClassTests_u import *
from tests.commons.testHelpers.testMods import *

class Test_modTool_u(CommonClassTests_u, ModTests, unittest.TestCase):
    """
        testing class of the ModTool

            heritage:
                CommonClassTests_u
                ModTests

            test list (in addition to the inherited tests):
                class conformity
                creation
                check methods
                senna version
                sheet errors
                mod errors
                find methods
                checksum and paths
                authorizations path
                sheet methods
                authorization methods
                enabled at start
                damaged authorizations
                load mod class
                load mod class with imports
                load mod class with errors
                load mod class refused
                load mod class stopped by the user
                file loader
                forget mod modules
                mod log
                mod files state
    """

    coreClass = ModTool

    def setUp(self):
        ModTests.setUp(self)
        self.instance = ModTool(id=1, toolId=10, toolConfig={"timeout": 5}, readOnly=False, description="testDescription", tags=["testTag"], priority=2)

    def test_class_conformity(self):
        assert isinstance(self.instance, Tool)
        assert (self.instance.classType, self.instance.className, self.instance.toolType, self.instance.toolName) == ("ModTool", "ModTool", "modTool", "ModTool")
        assert self.instance.isConform == True

    def test_creation(self):
        tool = ModTool()
        assert tool.readOnly == True
        assert (tool.toolVersion, tool.description) == ("1.0.0", "instance of mod tool")

        with self.assertRaises(TypeError):
            ModTool(toolName=1)

    def test_check_methods(self):
        for version in ("1", "1.0.0", "12.3"):
            assert ModTool.check_version_conformity(version) == True, version
        for version in ("", "1.", ".1", "1..0", "a", "1.0b", "-1", "\u00b2", "\u0661", "1" * 101, 1, None):
            assert ModTool.check_version_conformity(version) == False, version

        for startFile in ("main.py", "code/my_mod.py", "code/data/main.py"):
            assert ModTool.check_start_file_conformity(startFile) == True, startFile
        for startFile in ("", ".py", "main.txt", "my-mod.py", "my.mod.py", "my code/main.py", "../main.py", "data/main.py", "/main.py", 1, None):
            assert ModTool.check_start_file_conformity(startFile) == False, startFile

        for requiredMods in ([], ["garden"], ["garden", "clock"], [str(number) for number in range(100)]):
            assert ModTool.check_required_mods_conformity(requiredMods) == True
        for requiredMods in (["garden", "garden"], [""], [1], [[]], ["a\nb"], "garden", None, [str(number) for number in range(101)]):
            assert ModTool.check_required_mods_conformity(requiredMods) == False

        assert ModTool.check_sheet_conformity({"name": "weather"}) == True
        assert ModTool.check_sheet_conformity({}) == False
        assert ModTool.is_mod_conform(self.create_folder()) == True
        assert ModTool.is_mod_conform(self.directory) == False

    def test_senna_version(self):
        for awaited, senna in [("1.0.0", "1.0.0"), ("1.0", "1.0.0"), ("1.0.0", "1.0"), ("1.9.0", "1.10.0"), ("1.9", "2")]:
            assert ModTool.is_senna_version_sufficient(awaited, senna) == True, (awaited, senna)
        for awaited, senna in [("1.0.1", "1.0.0"), ("1.0.1", "1.0"), ("1.10.0", "1.9.0"), ("bad", "1.0"), ("1.0", "bad"), (None, "1.0")]:
            assert ModTool.is_senna_version_sufficient(awaited, senna) == False, (awaited, senna)
        assert ModTool.is_senna_version_sufficient(SENNA_VERSION) == True

    def test_sheet_errors(self):
        for name, badValue in [("name", ""), ("name", "a\nb"), ("version", ""), ("version", 1), ("author", None), ("description", "a" * 1001), ("startFile", "../main.py"), ("sennaVersion", "last"), ("requiredMods", "garden")]:
            errors = ModTool.get_sheet_errors({"name": "weather"} | {name: badValue})
            assert len(errors) == 1, name
            assert errors[0].startswith(name), errors

        assert ModTool.get_sheet_errors({"name": "weather", "unknown": 1}) == []
        assert ModTool.get_sheet_errors([]) == ["mod.json must contain a json object"]

    def test_mod_errors(self):
        path = self.create_folder()
        sheetPath = os.path.join(path, "mod.json")
        assert ModTool.get_mod_errors(path) == []

        self.write_file(sheetPath, "{bad json")
        assert ModTool.get_mod_errors(path) == ["mod.json must contain a json object"]

        self.write_file(sheetPath, '{"name": "weather", "startFile": "other.py"}')
        assert ModTool.get_mod_errors(path) == ["startFile is not found"]

        self.write_file(sheetPath, " " * (MAX_APPLICATION_SHEET_SIZE + 1))
        assert ModTool.get_mod_errors(path) == ["mod.json is too big"]

        for badDirectory in (self.directory, "", None, 1):
            assert ModTool.get_mod_errors(badDirectory) == ["mod.json is not found"]

    def test_find_methods(self):
        weather = self.create_folder("weather")
        clock = self.create_folder("clock")
        refused = self.create_folder("refused", version=1)
        os.mkdir(os.path.join(self.modsDirectory, "not a mod"))

        assert ModTool.find_mods(self.modsDirectory) == [clock, weather]
        assert ModTool.find_refused_mods(self.modsDirectory) == [refused]

        for badDirectory in (os.path.join(self.directory, "unknown"), "", None):
            assert ModTool.find_mods(badDirectory) == []
            assert ModTool.find_refused_mods(badDirectory) == []

    def test_checksum_and_paths(self):
        path = self.create_folder()
        checksum = ModTool.get_mod_checksum(path)
        assert len(checksum) == 64

        # the data can change, not the code
        assert ModTool.write_mod_log(path, "message") == True
        assert ModTool.get_mod_checksum(path) == checksum
        self.write_file(os.path.join(path, "main.py"), "changed")
        assert ModTool.get_mod_checksum(path) != checksum
        assert ModTool.get_mod_checksum(None) == ""

        assert ModTool.get_mod_file_path("weather", "save.txt") == os.path.join("weather", "data", "save.txt")
        assert ModTool.get_mod_file_path("", "save.txt") == ""

        # each folder has its own python name
        assert ModTool.get_module_name(path).isidentifier() == True
        assert ModTool.get_module_name(path) == ModTool.get_module_name(path)
        assert ModTool.get_module_name(path) != ModTool.get_module_name(self.directory)

    def test_authorizations_path(self):
        assert ModTool.get_authorizations_path() == os.path.join(self.directory, "user", "authorizations.json")
        assert ModTool.set_authorizations_path(1) == False
        assert ModTool.set_authorizations_path("") == True
        assert ModTool.get_authorizations_path() == os.path.join(os.path.expanduser("~"), ".senna", "modAuthorizations.json")

    def test_sheet_methods(self):
        path = self.create_folder(author="tetrew", unknown="kept")
        sheet = {"name": "weather", "version": "1.0.0", "author": "tetrew", "description": "", "startFile": "main.py", "sennaVersion": "1.0.0", "requiredMods": []}
        assert ModTool.read_mod_sheet(path) == sheet
        assert ModTool.read_mod_sheet(self.directory) == {}

        assert ModTool.write_mod_sheet(path, sheet | {"requiredMods": ["garden"]}) == True
        assert ModTool.read_mod_sheet(path) == sheet | {"requiredMods": ["garden"]}
        assert JsonFileTool.read_json_file(os.path.join(path, "mod.json"))["unknown"] == "kept"

        # new mod
        newPath = os.path.join(self.modsDirectory, "new")
        os.mkdir(newPath)
        assert ModTool.write_mod_sheet(newPath, {"name": "new"}) == True
        assert JsonFileTool.read_json_file(os.path.join(newPath, "mod.json")) == sheet | {"name": "new", "author": ""}

        for values in ((path, {"name": ""}), (path, None), ("", sheet), (None, sheet), (os.path.join(self.directory, "unknown"), sheet)):
            assert ModTool.write_mod_sheet(*values) == False

        # sheet changed between the check and the reading
        with mock.patch.object(JsonFileTool, "read_json_file", side_effect=[{"name": "weather"}, False]):
            assert ModTool.read_mod_sheet(path) == {}

    def test_authorization_methods(self):
        path = self.create_folder()
        checksum = ModTool.get_mod_checksum(path)
        assert ModTool.is_mod_authorized(path) == False
        assert ModTool.get_authorized_checksum(path) == ""
        assert ModTool.revoke_mod_authorization(path) == False

        for badChecksum in ("", "bad", None, 1):
            assert ModTool.authorize_mod(path, badChecksum) == False
        assert ModTool.authorize_mod(self.directory, ModTool.get_mod_checksum(self.directory)) == False
        assert ModTool.read_authorizations() == {}

        assert ModTool.authorize_mod(path, checksum) == True
        assert ModTool.is_mod_authorized(path) == True
        assert ModTool.get_authorized_checksum(path) == checksum
        assert ModTool.read_authorizations() == {os.path.normcase(path): {"checksum": checksum, "isEnabledAtStart": True}}

        # another mod is not authorized
        assert ModTool.is_mod_authorized(self.create_folder("clock")) == False

        assert ModTool.revoke_mod_authorization(path) == True
        assert ModTool.is_mod_authorized(path) == False

        # the permissions of the folder can not be changed: the file is still written
        ModTool.set_authorizations_path(os.path.join(self.directory, "usbKey", "authorizations.json"))
        with mock.patch("os.chmod", side_effect=OSError("refused")):
            assert ModTool.write_authorizations({}) == True

    def test_enabled_at_start(self):
        path = self.create_folder()
        assert ModTool.is_mod_enabled_at_start(path) == False
        assert ModTool.set_mod_enabled_at_start(path, True) == False

        self.authorize_folder(path)
        assert ModTool.is_mod_enabled_at_start(path) == True
        assert ModTool.set_mod_enabled_at_start(path, "bad") == False
        assert ModTool.set_mod_enabled_at_start(path, False) == True
        assert ModTool.is_mod_enabled_at_start(path) == False
        assert ModTool.is_mod_authorized(path) == True

    def test_damaged_authorizations(self):
        path = self.create_folder()
        os.mkdir(os.path.join(self.directory, "user"))
        name = path.replace("\\", "/")

        for content in ("{bad", "[]", '{"%s": 1}' % name, '{"%s": {}}' % name, '{"%s": {"checksum": 1, "isEnabledAtStart": true}}' % name, '{"%s": {"checksum": "a", "isEnabledAtStart": 1}}' % name):
            self.write_file(ModTool.get_authorizations_path(), content)
            assert ModTool.read_authorizations() == {}, content
            assert ModTool.is_mod_authorized(path) == False

    def test_load_mod_class(self):
        path = self.create_folder()
        self.authorize_folder(path)
        result = ModTool.load_mod_class(path, Mod)
        assert result["errorName"] == ""
        assert result["modClass"].__name__ == "TestedMod"
        assert issubclass(result["modClass"], Mod)

        # the new content is loaded the next time
        self.write_file(os.path.join(path, "main.py"), SIMPLE_CODE.replace("TestedMod", "NewMod"))
        self.authorize_folder(path)
        assert ModTool.load_mod_class(path, Mod)["modClass"].__name__ == "NewMod"
        assert sys.meta_path.count(ModFileLoader) == 1

        # python wrote nothing in the folder
        assert sorted(os.listdir(path)) == ["main.py", "mod.json"]

    def test_load_mod_class_with_imports(self):
        code = "import json\nfrom .helper import HELP\nfrom ..tools import tool\nfrom classes.mods.mod import Mod\nclass First(Mod):\n    pass\nclass Second(First):\n    values = (HELP, tool.NAME, json.dumps([1]))\n"
        path = self.create_folder(startFile="code/main.py")
        for folder in ("code", "tools"):
            os.mkdir(os.path.join(path, folder))
        for name, content in [("code/main.py", code), ("code/helper.py", "HELP = 'help'"), ("tools/tool.py", "NAME = 'tool'"), ("json.py", "raise RuntimeError('bad json')")]:
            self.write_file(os.path.join(path, name), content)
        self.authorize_folder(path)

        # the daughter is taken, and the json of python is not replaced
        result = ModTool.load_mod_class(path, Mod)
        assert result["modClass"] is not None, self.read_log(path)
        assert (result["modClass"].__name__, result["modClass"].values) == ("Second", ("help", "tool", "[1]"))

    def test_load_mod_class_with_errors(self):
        code = "from classes.mods.mod import Mod\n"

        for number, (badCode, errorName, text) in enumerate([
                (code, "", "0 found"),
                (code + "class A(Mod):\n    pass\nclass B(Mod):\n    pass\n", "", "2 found"),
                ("bad code", "SyntaxError", "SyntaxError"),
                ("import unknownModule", "ModuleNotFoundError", "unknownModule"),
                ("from .unknown import a", "ModuleNotFoundError", "unknown"),
                ("exit(3)", "SystemExit", "SystemExit"),
                ("1 / 0", "ZeroDivisionError", "ZeroDivisionError")]):
            path = self.create_folder(f"bad{number}", badCode)
            self.authorize_folder(path)
            assert ModTool.load_mod_class(path, Mod) == {"modClass": None, "errorName": errorName}, badCode
            assert text in self.read_log(path)

    def test_load_mod_class_refused(self):
        path = self.create_folder()
        assert ModTool.load_mod_class(path, Mod) == {"modClass": None, "errorName": ""}
        assert "load refused" in self.read_log(path)
        assert ModTool.load_mod_class(self.directory, Mod) == {"modClass": None, "errorName": ""}

    def test_load_mod_class_stopped_by_the_user(self):
        path = self.create_folder(code="raise KeyboardInterrupt()")
        self.authorize_folder(path)
        with self.assertRaises(KeyboardInterrupt):
            ModTool.load_mod_class(path, Mod)

    def test_file_loader(self):
        # the files which are not in a mod are searched normally
        assert ModFileLoader.find_spec("json") is None
        assert ModFileLoader.find_spec("sennaMod_unknown.main", []) is None

        path = self.create_folder()
        self.authorize_folder(path)
        ModTool.load_mod_class(path, Mod)
        name = ModTool.get_module_name(path)
        assert ModFileLoader.find_spec(name) is None
        specification = ModFileLoader.find_spec(f"{name}.main", [path])
        assert specification.origin == os.path.join(path, "main.py")
        assert specification.loader.get_code(f"{name}.main") is not None

        for unknownName in ("unknown", "data", "Data"):
            with self.assertRaises(ModuleNotFoundError):
                ModFileLoader.find_spec(f"{name}.{unknownName}", [path])

        # mod forgotten
        ModTool.forget_mod_modules(path)
        with self.assertRaises(ImportError):
            specification.loader.get_code(f"{name}.main")

    def test_forget_mod_modules(self):
        path = self.create_folder()
        assert ModTool.forget_mod_modules(path) == False
        self.authorize_folder(path)
        ModTool.load_mod_class(path, Mod)
        name = ModTool.get_module_name(path)
        assert name in sys.modules and f"{name}.main" in sys.modules

        assert ModTool.forget_mod_modules(path) == True
        assert [module for module in sys.modules if module.startswith(name)] == []
        assert name not in ModFileLoader.authorizedMods

    def test_mod_log(self):
        path = self.create_folder()
        assert ModTool.write_mod_log(path, "first message") == True
        assert ModTool.write_mod_log(path, "second message", "ERROR") == True
        assert "first message" in self.read_log(path)

        with mock.patch.object(LogFileTool, "is_log_rotation_needed", return_value=True):
            assert ModTool.write_mod_log(path, "third message") == True
        assert "first message" not in self.read_log(path)

        for values in (("", "a"), (os.path.join(self.directory, "unknown"), "a"), (path, "a", "BAD LEVEL")):
            assert ModTool.write_mod_log(*values) == False

    def test_mod_files_state(self):
        path = self.create_folder()
        filePath = os.path.join(path, BASIC_MOD_START_FILE)
        states = [ModTool.get_mod_files_state(path)]
        assert ModTool.get_mod_files_state(path) == states[0]

        # content with another size, new file, date changed, file removed
        self.write_file(filePath, "# changed")
        states.append(ModTool.get_mod_files_state(path))
        self.write_file(os.path.join(path, "other.py"), "")
        states.append(ModTool.get_mod_files_state(path))
        os.utime(filePath, (1, 1))
        states.append(ModTool.get_mod_files_state(path))
        os.remove(filePath)
        states.append(ModTool.get_mod_files_state(path))
        assert "" not in states
        assert len(set(states)) == len(states)

        # the data folder can change
        os.mkdir(os.path.join(path, "data"))
        self.write_file(os.path.join(path, "data", "values.txt"), "")
        assert ModTool.get_mod_files_state(path) == states[-1]

        for badPath in ("", None, os.path.join(self.directory, "unknown")):
            assert ModTool.get_mod_files_state(badPath) == ""
        with mock.patch.object(ApplicationTool, "get_application_files", return_value=[os.path.join(path, "removed.py")]):
            assert ModTool.get_mod_files_state(path) == ""
