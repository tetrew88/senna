"""extra import"""
import os
import unittest
from unittest import mock

"""core imports"""
from classes.events.event import Event
from classes.mods.mod import *
from tests.commons.commonClassTests_u import *
from tests.commons.testHelpers.testMods import *

class Test_mod_u(CommonClassTests_u, ModTests, unittest.TestCase):
    """
        testing class of the Mod

            heritage:
                CommonClassTests_u
                ModTests

            test list (in addition to the inherited tests):
                class conformity
                creation
                creation with bad values
                init from directory
                properties
                readOnly properties
                required mods are a copy
                check methods
                set mod state
                class registry methods
                methods to write
                log and data path
                sheet methods
                authorization methods
                methods of a locked class
                update
                to_dict and from_dict
                refusal of the mother
                __str__
    """

    coreClass = Mod

    values = {"modName": "weather", "modVersion": "2.0.0", "modAuthor": "tetrew", "modDescription": "add the weather", "modStartFile": "code/main.py", "modSennaVersion": "1.1", "modRequiredMods": ["garden"]}

    def setUp(self):
        ModTests.setUp(self)
        self.instance = Mod(modDirectory=self.directory, **self.values, id=1, readOnly=False, description="testDescription", tags=["testTag"], priority=2)

    def test_class_conformity(self):
        assert isinstance(self.instance, MainClass)
        assert (self.instance.classType, self.instance.className) == ("Mod", "Mod")
        assert self.instance.isConform == True

    def test_creation(self):
        for name, value in self.values.items():
            assert getattr(self.instance, name) == value
        assert self.instance.modDirectory == self.directory

        mod = Mod()
        assert mod.readOnly == True
        assert (mod.modDirectory, mod.modName, mod.modVersion, mod.modAuthor, mod.modDescription, mod.modStartFile, mod.modSennaVersion, mod.modRequiredMods) == ("", "", "1.0.0", "", "", "main.py", "1.0.0", [])
        assert (mod.modChecksum, mod.modState) == ("", "disabled")

    def test_creation_with_bad_values(self):
        for values in ({"modDirectory": 1}, {"modName": "a\nb"}, {"modVersion": 1}, {"modAuthor": None}, {"modDescription": "a" * 1001}, {"modStartFile": "../main.py"}, {"modSennaVersion": "last"}, {"modRequiredMods": "garden"}, {"id": "bad"}):
            with self.assertRaises(TypeError):
                Mod(**values)

    def test_init_from_directory(self):
        path = self.create_folder(author="tetrew", requiredMods=["garden"])
        mod = Mod.__init_from_directory__(path)
        assert mod.readOnly == True
        assert (mod.modDirectory, mod.modName, mod.modAuthor, mod.modRequiredMods) == (path, "weather", "tetrew", ["garden"])
        assert mod.modChecksum == ModTool.get_mod_checksum(path)

        class UserMod(Mod):
            pass
        assert type(UserMod.__init_from_directory__(path)) is UserMod

        with self.assertRaises(ValueError):
            Mod.__init_from_directory__(self.directory)

    def test_properties(self):
        badValues = {"modName": 1, "modVersion": "a\nb", "modAuthor": None, "modDescription": "a" * 1001, "modStartFile": "main.txt", "modSennaVersion": "a", "modRequiredMods": ["a", "a"]}
        newValues = {"modName": "clock", "modVersion": "3.0.0", "modAuthor": "", "modDescription": "a" * 1000, "modStartFile": "clock.py", "modSennaVersion": "2", "modRequiredMods": []}

        for name, value in newValues.items():
            setattr(self.instance, name, value)
            assert getattr(self.instance, name) == value
            with self.assertRaises(TypeError):
                setattr(self.instance, name, badValues[name])
            assert getattr(self.instance, name) == value
        assert self.instance.instanceVersion == 8

        self.instance.lock()
        for name, value in newValues.items():
            with self.assertRaises(PermissionError):
                setattr(self.instance, name, value)

    def test_readOnly_properties(self):
        for name in ("modDirectory", "modChecksum", "modState"):
            with self.assertRaises(PermissionError):
                setattr(self.instance, name, "")

    def test_required_mods_are_a_copy(self):
        names = ["garden"]
        mod = Mod(modRequiredMods=names, readOnly=False)
        names.append("clock")
        mod.modRequiredMods.append("clock")
        assert mod.modRequiredMods == ["garden"]

        mod.modRequiredMods = names
        names.append("lamp")
        assert mod.modRequiredMods == ["garden", "clock"]

    def test_check_methods(self):
        for name, badValue in [("modDirectory", 1), ("modName", "a\nb"), ("modVersion", 1), ("modAuthor", 1), ("modDescription", 1), ("modStartFile", "main.txt"), ("modSennaVersion", ""), ("modRequiredMods", "garden"), ("modChecksum", 1), ("modState", "bad")]:
            mod = Mod()
            assert getattr(mod, f"check_{name}_conformity")() == True
            setattr(mod, f"_{name}", badValue)
            assert getattr(mod, f"check_{name}_conformity")() == False
            assert mod.check_attributes_conformity() == False

        mod = Mod()
        mod._id = "bad"
        assert mod.check_attributes_conformity() == False

    def test_set_mod_state(self):
        for state in MOD_STATES:
            assert self.instance.set_mod_state(state) == True
            assert self.instance.modState == state
        assert self.instance.set_mod_state("bad") == False
        self.instance.lock()
        assert self.instance.set_mod_state("enabled") == False
        assert self.instance.modState == "crashed"

    def test_class_registry_methods(self):
        class RainDetected(Event):
            pass

        # not enabled by a manager
        assert self.instance.register_class(RainDetected) == False
        assert self.instance.get_class("Event") is None

        registry = ClassRegistry(readOnly=False)
        classes = {}
        self.instance.set_class_registry(registry, classes)
        assert self.instance.register_class(RainDetected) == True
        assert self.instance.register_class(RainDetected) == False
        assert self.instance.register_class("bad") == False
        assert classes == {"RainDetected": RainDetected}
        assert self.instance.get_class("RainDetected") is RainDetected
        assert self.instance.get_class("Event") is Event

    def test_methods_to_write(self):
        assert self.instance.on_enable() is None
        assert self.instance.on_disable() is None

    def test_log_and_data_path(self):
        mod = Mod.__init_from_directory__(self.create_folder())
        assert mod.write_log("message", "WARNING") == True
        assert "message" in self.read_log(mod.modDirectory)
        assert mod.get_data_path("save.txt") == os.path.join(mod.modDirectory, "data", "save.txt")
        assert Mod().write_log("message") == False
        assert Mod().get_data_path("save.txt") == ""

    def test_sheet_methods(self):
        mod = Mod.__init_from_directory__(self.create_folder(), readOnly=False)
        assert mod.authorize() == True
        checksum = mod.modChecksum
        mod.modVersion = "2.0.0"
        assert mod.save_sheet() == True
        assert mod.modChecksum != checksum
        assert mod.is_authorized() == False
        assert ModTool.read_mod_sheet(mod.modDirectory) == mod.get_sheet()

        assert ModTool.write_mod_sheet(mod.modDirectory, {"name": "changed", "requiredMods": ["garden"]}) == True
        assert mod.reload() == True
        assert (mod.modName, mod.modVersion, mod.modRequiredMods) == ("changed", "1.0.0", ["garden"])
        assert mod.modChecksum == ModTool.get_mod_checksum(mod.modDirectory)

        mod.modName = ""
        assert mod.save_sheet() == False
        os.unlink(os.path.join(mod.modDirectory, "main.py"))
        assert mod.reload() == False

    def test_authorization_methods(self):
        mod = Mod.__init_from_directory__(self.create_folder(), readOnly=False)
        assert mod.is_authorized() == False
        assert mod.authorize() == True
        assert mod.is_authorized() == True
        assert mod.revoke_authorization() == True
        assert mod.is_authorized() == False
        assert mod.revoke_authorization() == False

        # the content changed since the creation of the class
        self.write_file(os.path.join(mod.modDirectory, "main.py"), "changed")
        assert mod.authorize() == False
        assert mod.reload() == True
        assert mod.authorize() == True

    def test_methods_of_a_locked_class(self):
        self.instance.lock()
        data = self.instance.to_dict()
        for name in ("save_sheet", "reload", "authorize", "revoke_authorization"):
            assert getattr(self.instance, name)() == False, name
        assert self.instance.to_dict() == data

    def test_update(self):
        values = {"modName": "clock", "modVersion": "3.0.0", "modAuthor": "", "modDescription": "", "modStartFile": "clock.py", "modSennaVersion": "2", "modRequiredMods": [], "description": "updated"}
        assert self.instance.update(values | {"unknown": 1}) == True
        for name, value in values.items():
            assert getattr(self.instance, name) == value, name

        assert self.instance.update({"unknown": 1}) == False
        assert self.instance.update("bad") == False
        with self.assertRaises(TypeError):
            self.instance.update({"modName": 1})

        self.instance.lock()
        assert self.instance.update({"modName": "locked"}) == False

    def test_to_dict_and_from_dict(self):
        self.instance.set_mod_state("crashed")
        data = self.instance.to_dict()
        for name, value in self.values.items():
            assert data[name] == value
        assert (data["modDirectory"], data["modState"]) == (self.directory, "crashed")

        mod = Mod(readOnly=False)
        assert mod.from_dict(data) == True
        assert mod == self.instance

        for badData in (data | {"modState": "bad", "modName": "refused"}, data | {"modChecksum": 1}, {"modName": "refused"}, "bad"):
            assert mod.from_dict(badData) == False
            assert mod.modName == "weather"

        self.instance.lock()
        assert self.instance.from_dict(data) == False
        mod._modName = 1
        assert mod.to_dict() == {}

    def test_refusal_of_the_mother(self):
        data = self.instance.to_dict()

        with mock.patch.object(MainClass, "from_dict", return_value=False):
            assert self.instance.from_dict(data) == False
        with mock.patch.object(MainClass, "to_dict", return_value=False):
            assert self.instance.to_dict() == {}

    def test__str__(self):
        text = str(self.instance)
        for name, value in self.values.items():
            assert f"{name}: {value}" in text
        assert "modState: disabled" in text

        self.instance._modName = 1
        assert str(self.instance) == NOT_CONFORM_TEXT
