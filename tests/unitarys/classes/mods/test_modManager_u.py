"""extra import"""
import os
import unittest
from unittest import mock

"""core imports"""
from classes.mods.modManager import *
from tests.commons.commonClassTests_u import *
from tests.commons.testHelpers.testMods import *

class Test_modManager_u(CommonClassTests_u, ModTests, unittest.TestCase):
    """
        testing class of the ModManager

            heritage:
                CommonClassTests_u
                ModTests

            test list (in addition to the inherited tests):
                class conformity
                creation
                properties
                check methods
                set class registry
                find mods
                find mods again
                mod known during the search
                add and remove mods
                get methods
                order methods
                enable errors
                authorization methods
                authorization of the shown files
                last crash
                enable mod
                enable mod refused
                enable mod with required mods
                enable mod with a crash
                bad classes
                enable mods
                mod removed by on_event
                disable mod
                disable mods
                classes of the mods
                locked registry
                call mod
                crash mod
                stop asked by the user
                methods of a locked manager
                event methods
                log
                update
                to_dict and from_dict
                __str__
    """

    coreClass = ModManager

    def setUp(self):
        ModTests.setUp(self)
        self.instance = ModManager(modsDirectory="mods", logFilePath="mods.log", id=1, readOnly=False, description="testDescription", tags=["testTag"], priority=2)

    def test_class_conformity(self):
        assert isinstance(self.instance, MainClass)
        assert (self.instance.classType, self.instance.className) == ("ModManager", "ModManager")
        assert self.instance.isConform == True

    def test_creation(self):
        assert (self.instance.modsDirectory, self.instance.logFilePath) == ("mods", "mods.log")
        manager = ModManager()
        assert manager.readOnly == True
        assert (manager.modsDirectory, manager.logFilePath, manager.modsNames, manager.enabledModsNames) == ("", "", [], [])
        assert isinstance(manager.classRegistry, ClassRegistry)

        for values in ({"modsDirectory": 1}, {"logFilePath": None}, {"id": "bad"}):
            with self.assertRaises(TypeError):
                ModManager(**values)

    def test_properties(self):
        for name in ("modsDirectory", "logFilePath"):
            setattr(self.instance, name, "new")
            assert getattr(self.instance, name) == "new"
            with self.assertRaises(TypeError):
                setattr(self.instance, name, 1)

        for name in ("classRegistry", "modsNames", "enabledModsNames"):
            with self.assertRaises(PermissionError):
                setattr(self.instance, name, [])

        self.instance.lock()
        for name in ("modsDirectory", "logFilePath"):
            with self.assertRaises(PermissionError):
                setattr(self.instance, name, "locked")

    def test_check_methods(self):
        for name, badValue in [("modsDirectory", 1), ("logFilePath", 1), ("id", "bad")]:
            manager = ModManager()
            assert getattr(manager, f"check_{name}_conformity")() == True
            setattr(manager, f"_{name}", badValue)
            assert getattr(manager, f"check_{name}_conformity")() == False
            assert manager.check_attributes_conformity() == False

    def test_set_class_registry(self):
        self.create_folder()
        manager = self.create_manager("weather")
        registry = ClassRegistry(readOnly=False)
        assert manager.set_class_registry("bad") == False
        assert manager.set_class_registry(registry) == True
        assert manager.classRegistry is registry

        assert manager.enable_mod("weather") == True
        assert manager.set_class_registry(ClassRegistry()) == False

    def test_find_mods(self):
        self.create_folder("weather")
        self.create_folder("clock")
        self.create_folder("refused", version=1)
        manager = TestedModManager(modsDirectory=self.modsDirectory, readOnly=False)
        assert manager.find_mods() == ["clock", "weather"]
        assert manager.modsNames == ["clock", "weather"]
        assert manager.enabledModsNames == []
        assert manager.find_mods() == []

        # two mods with the same name: only the first one is kept
        self.write_file(os.path.join(self.create_folder("weatherCopy"), "mod.json"), '{"name": "weather"}')
        assert manager.find_mods() == []
        assert manager.read_events() == [("FailedRegisterMod", "weather")]

        # files changed during the search
        self.create_folder("lamp")
        with mock.patch.object(Mod, "__init_from_directory__", side_effect=ValueError("changed")):
            assert manager.find_mods() == []

    def test_find_mods_again(self):
        path = self.create_folder("weather")
        self.create_folder("clock")
        manager = self.create_manager("weather", "clock")
        mod = manager.get_mod("weather")
        assert manager.enable_mod("clock") == True

        # the new sheet is read, except for an enabled mod
        for directory in (path, os.path.join(self.modsDirectory, "clock")):
            assert ModTool.write_mod_sheet(directory, {"name": "changed"}) == True
        assert manager.find_mods() == ["changed"]
        assert manager.modsNames == ["changed", "clock"]
        assert manager.get_mod("changed") is mod
        assert mod.modChecksum == ModTool.get_mod_checksum(path)

    def test_mod_known_during_the_search(self):
        path = self.create_folder("weather")
        self.create_folder("clock")
        manager = self.create_manager()
        mod = manager.get_mod("weather")
        namesDuringTheSearch = []

        with mock.patch.object(Mod, "reload", side_effect=lambda: namesDuringTheSearch.append(manager.modsNames)):
            assert manager.find_mods() == []
        assert namesDuringTheSearch == [["clock", "weather"], ["clock", "weather"]]

        # same instance after another name
        self.write_file(os.path.join(path, "mod.json"), '{"name": "sky"}')
        assert manager.find_mods() == ["sky"]
        assert manager.get_mod("sky") is mod
        assert manager.modsNames == ["clock", "sky"]

        # the new name is already used
        self.write_file(os.path.join(path, "mod.json"), '{"name": "clock"}')
        assert manager.find_mods() == []
        assert manager.modsNames == ["clock"]
        assert manager.read_events() == [("FailedRegisterMod", "clock")]

    def test_add_and_remove_mods(self):
        manager = TestedModManager(readOnly=False)
        mod = Mod.__init_from_directory__(self.create_folder(), readOnly=False)
        assert mod.authorize() == True
        assert manager.add_mod(mod) == True
        assert manager.add_mod(mod) == False
        assert manager.read_events() == []

        for badMod in (Mod(readOnly=False), Mod(modName="locked"), "bad", None):
            assert manager.add_mod(badMod) == False
        assert manager.add_mod(Mod(modName="weather", readOnly=False)) == False
        assert manager.read_events() == [("FailedRegisterMod", "weather")]

        assert manager.enable_mod("weather") == True
        assert manager.remove_mod("weather") == False
        assert manager.disable_mod("weather") == True
        assert manager.remove_mod("weather") == True
        assert manager.remove_mod("weather") == False
        assert manager.modsNames == []

    def test_get_methods(self):
        self.create_folder("weather")
        self.create_folder("clock")
        manager = self.create_manager("weather")
        assert manager.get_unauthorized_mods() == ["clock"]
        assert manager.get_mod("weather").modName == "weather"
        assert manager.get_loaded_mod("weather") is None
        assert manager.enable_mod("weather") == True
        assert type(manager.get_loaded_mod("weather")).__name__ == "TestedMod"
        assert manager.get_loaded_mod("weather").modState == "enabled"

        for badName in ("unknown", None, []):
            assert manager.get_mod(badName) is None
            assert manager.get_loaded_mod(badName) is None

    def test_order_methods(self):
        manager = ModManager(readOnly=False)
        for name, requiredMods in {"a": ["b", "c"], "b": ["d"], "c": ["d"], "d": [], "lost": ["unknown"], "first": ["second"], "second": ["first"], "itself": ["itself"]}.items():
            assert manager.add_mod(Mod(modName=name, modRequiredMods=requiredMods, readOnly=False)) == True

        assert manager.get_required_mods("a") == ["b", "c", "d"]
        assert manager.get_enable_order("a") == ["d", "b", "c", "a"]
        assert manager.get_enable_order("d") == ["d"]
        assert manager.get_required_mods("first") == ["second"]
        for name in ("lost", "first", "itself", "unknown", []):
            assert manager.get_enable_order(name) == [], name

    def test_enable_errors(self):
        self.create_folder("weather", requiredMods=["clock", "unknown"])
        self.create_folder("clock")
        self.create_folder("future", sennaVersion="999.0")
        damaged = self.create_folder("damaged")
        self.create_folder("first", requiredMods=["second"])
        self.create_folder("second", requiredMods=["first"])
        manager = self.create_manager("weather", "first", "second", "future", "damaged")
        os.unlink(os.path.join(damaged, "main.py"))

        assert manager.get_enable_errors("weather") == ["mod not authorized: clock", "required mod not found: unknown"]
        assert manager.get_enable_errors("future") == ["mod which needs a more recent version of senna: future"]
        assert manager.get_enable_errors("damaged") == ["mod not conform: damaged"]
        assert manager.get_enable_errors("first") == ["mods which require each other"]
        assert manager.get_enable_errors("unknown") == ["the mod is not found"]

        assert manager.get_mod("clock").authorize() == True
        assert manager.get_enable_errors("clock") == []

    def test_authorization_methods(self):
        path = self.create_folder()
        manager = self.create_manager()
        assert manager.authorize_mod("unknown") == False
        assert manager.revoke_mod_authorization("unknown") == False
        assert manager.revoke_mod_authorization("weather") == False
        assert manager.authorize_mod("weather") == True
        assert manager.get_mod("weather").modState == "disabled"
        assert manager.read_events() == [("ModNotFound", ""), ("ModNotFound", ""), ("ModAuthorized", "weather")]

        assert manager.enable_mod("weather") == True
        assert manager.revoke_mod_authorization("weather") == True
        assert manager.enabledModsNames == []
        assert manager.read_events() == [("ModEnabled", "weather"), ("ModDisabled", "weather"), ("ModAuthorizationRevoked", "weather")]

        # a file changed since it was read
        self.write_file(os.path.join(path, "main.py"), "changed")
        assert manager.authorize_mod("weather") == False
        assert manager.read_events() == [("FailedAuthorizeMod", "weather")]

    def test_authorization_of_the_shown_files(self):
        path = self.create_folder()
        manager = self.create_manager()
        shownChecksum = manager.get_mod("weather").modChecksum

        # the files are read again after they were shown to the user
        self.write_file(os.path.join(path, "main.py"), CLASS_CODE)
        manager.find_mods()
        for badChecksum in (shownChecksum, "bad", None):
            assert manager.authorize_mod("weather", badChecksum) == False
        assert manager.get_unauthorized_mods() == ["weather"]
        assert manager.authorize_mod("weather", manager.get_mod("weather").modChecksum) == True
        assert manager.get_unauthorized_mods() == []

    def test_last_crash(self):
        self.create_folder()
        manager = self.create_manager("weather")
        assert manager.enable_mod("weather") == True
        for name in ("weather", "unknown", None):
            assert manager.get_last_crash(name) is None

        manager.call_mod("weather", "divide", 0)
        firstCrash = manager.get_last_crash("weather")
        assert firstCrash.modErrorName == "ZeroDivisionError"
        assert firstCrash in manager.events

        # it stays after a new start, until the next crash
        assert manager.enable_mod("weather") == True
        assert manager.get_last_crash("weather") is firstCrash
        manager.call_mod("weather", "divide", 0)
        assert manager.get_last_crash("weather") is not firstCrash

        # another mod can take the same name
        assert manager.remove_mod("weather") == True
        assert manager.get_last_crash("weather") is None

    def test_enable_mod(self):
        path = self.create_folder()
        manager = self.create_manager("weather")
        assert manager.enable_mod("weather") == True
        assert manager.get_mod("weather").modState == "enabled"
        assert manager.enabledModsNames == ["weather"]
        assert "hello" in self.read_log(path)
        assert manager.read_events() == [("ModEnabled", "weather")]

        assert manager.enable_mod("weather") == False
        assert manager.read_events() == [("FailedEnableMod", "weather")]

    def test_enable_mod_refused(self):
        self.create_folder("weather")
        self.create_folder("future", sennaVersion="999.0")
        self.create_folder("empty", "")
        manager = self.create_manager("future", "empty")
        for name in ("unknown", "weather", "future", "empty"):
            assert manager.enable_mod(name) == False
        assert manager.read_events() == [("ModNotFound", ""), ("ModNotAuthorized", "weather"), ("FailedEnableMod", "future"), ("FailedEnableMod", "empty")]
        assert manager.enabledModsNames == []

    def test_enable_mod_with_required_mods(self):
        self.create_folder("a", requiredMods=["b"])
        self.create_folder("b", requiredMods=["c"])
        self.create_folder("c")
        manager = self.create_manager("a", "b", "c")
        assert manager.enable_mod("c") == True
        assert manager.enable_mod("a") == True
        assert manager.enabledModsNames == ["c", "b", "a"]

        # a required mod crashes: the next ones are not enabled
        self.create_folder("d", requiredMods=["e"])
        self.create_folder("e", FAILING_CODE)
        manager = self.create_manager("d", "e")
        assert manager.enable_mod("d") == False
        assert manager.enabledModsNames == []
        assert manager.read_events() == [("ModCrashed", "e"), ("FailedEnableMod", "d")]
        assert (manager.get_mod("d").modState, manager.get_mod("e").modState) == ("disabled", "crashed")

    def test_enable_mod_with_a_crash(self):
        path = self.create_folder("weather", FAILING_CODE)
        self.create_folder("bad", "1 / 0")
        self.create_folder("exit", "exit(3)")
        manager = self.create_manager("weather", "bad", "exit")

        for name, errorName in [("weather", "RuntimeError"), ("bad", "ZeroDivisionError"), ("exit", "SystemExit")]:
            assert manager.enable_mod(name) == False
            assert manager.get_mod(name).modState == "crashed"
            assert (manager.events[-1].modErrorName, manager.events[-1].modAction) == (errorName, "enable")
            assert ModTool.is_mod_enabled_at_start(manager.get_mod(name).modDirectory) == False
            assert manager.read_events() == [("ModCrashed", name)]

        assert manager.enabledModsNames == []
        # on_disable is executed after the crash
        assert "test crash" in self.read_log(path)
        assert "goodbye" in self.read_log(path)

    def test_bad_classes(self):
        header = "from classes.mods.mod import Mod\nclass Bad(Mod):\n"
        for number, code in enumerate([
                "    def __init__(self):\n        pass\n",
                "    def __init__(self, **values):\n        pass\n",
                "    @classmethod\n    def __init_from_directory__(cls, *values, **others):\n        return None\n",
                "    def __init__(self, **values):\n        Mod.__init__(self, **values)\n        self._id = 'bad'\n"]):
            self.create_folder(f"bad{number}", header + code)
            manager = self.create_manager(f"bad{number}")
            assert manager.enable_mod(f"bad{number}") == False, code
            assert manager.read_events() == [("ModCrashed", f"bad{number}")]
            assert manager.enabledModsNames == []

    def test_enable_mods(self):
        self.create_folder("a", requiredMods=["b"])
        self.create_folder("b")
        self.create_folder("c")
        self.create_folder("d")
        self.create_folder("e")
        manager = self.create_manager("a", "b", "c", "d")
        assert ModTool.set_mod_enabled_at_start(manager.get_mod("d").modDirectory, False) == True
        assert manager.enable_mod("c") == True
        manager.read_events()

        assert manager.enable_mods() == ["b", "a"]
        assert manager.enabledModsNames == ["c", "b", "a"]
        assert manager.read_events() == [("ModEnabled", "b"), ("ModEnabled", "a"), ("ModNotAuthorized", "e")]

        # a disabled mod is not enabled by the one which requires it
        manager = self.create_manager()
        assert ModTool.set_mod_enabled_at_start(manager.get_mod("b").modDirectory, False) == True
        assert manager.enable_mods() == ["c"]
        assert manager.read_events() == [("FailedEnableMod", "a"), ("ModEnabled", "c"), ("ModNotAuthorized", "e")]

        # but the user can ask it
        assert manager.enable_mod("a") == True
        assert ModTool.is_mod_enabled_at_start(manager.get_mod("b").modDirectory) == True

    def test_mod_removed_by_on_event(self):
        self.create_folder("a")
        self.create_folder("b", requiredMods=["a"])
        manager = self.create_manager("a", "b")

        with mock.patch.object(manager, "on_event", side_effect=lambda event: manager.remove_mod("b")):
            assert manager.enable_mod("b") == False
        assert manager.enabledModsNames == ["a"]

        manager = self.create_manager("a", "b")
        with mock.patch.object(manager, "on_event", side_effect=lambda event: manager.remove_mod("b")):
            assert manager.enable_mods() == ["a"]

    def test_disable_mod(self):
        path = self.create_folder("a")
        self.create_folder("b", requiredMods=["a"])
        self.create_folder("c", requiredMods=["b"])
        self.create_folder("d")
        manager = self.create_manager("a", "b", "c", "d")
        assert manager.enable_mods() == ["a", "b", "c", "d"]
        manager.read_events()

        assert manager.disable_mod("a") == True
        assert manager.enabledModsNames == ["d"]
        assert manager.read_events() == [("ModDisabled", "c"), ("ModDisabled", "b"), ("ModDisabled", "a")]
        assert "goodbye" in self.read_log(path)
        assert manager.get_mod("a").modState == "disabled"
        assert [ModTool.is_mod_enabled_at_start(manager.get_mod(name).modDirectory) for name in "abcd"] == [False, True, True, True]

        assert manager.disable_mod("a") == False
        assert manager.disable_mod("unknown") == False
        assert manager.read_events() == [("FailedDisableMod", "a"), ("ModNotFound", "")]

    def test_disable_mods(self):
        self.create_folder("a", SIMPLE_CODE.replace('self.write_log("goodbye")', "1 / 0"))
        self.create_folder("b")
        manager = self.create_manager("a", "b")
        assert manager.enable_mods() == ["a", "b"]
        manager.read_events()

        # an error in on_disable does not stop the others
        assert manager.disable_mods() == True
        assert manager.enabledModsNames == []
        assert manager.events[-1].modAction == "disable"
        assert manager.read_events() == [("ModDisabled", "b"), ("ModCrashed", "a")]
        assert ModTool.is_mod_enabled_at_start(manager.get_mod("b").modDirectory) == True

        # already stopped
        assert manager.stop_mod("a") is None
        assert manager.read_events() == []

    def test_classes_of_the_mods(self):
        code = "from classes.mods.mod import Mod\nclass TestedMod(Mod):\n    def on_enable(self):\n        assert self.register_class(type('Host', (self.get_class('Host'),), {}), True) == True\n"
        for name in ("a", "b", "c"):
            self.create_folder(name, code)
        self.create_folder("rain", CLASS_CODE)
        manager = self.create_manager("a", "b", "c", "rain")
        coreClass = manager.classRegistry.get_class("Host")
        assert manager.enable_mods() == ["a", "b", "c", "rain"]
        assert manager.classRegistry.get_class("RainDetected") is not None
        hosts = {name: manager._modsClasses[name]["Host"] for name in "abc"}
        assert manager.classRegistry.get_class("Host") is hosts["c"]

        # the class of c stays when b is disabled, then the one of a comes back
        assert manager.disable_mod("b") == True
        assert manager.classRegistry.get_class("Host") is hosts["c"]
        assert manager.disable_mod("c") == True
        assert manager.classRegistry.get_class("Host") is hosts["a"]
        assert manager.disable_mods() == True
        assert manager.classRegistry.get_class("Host") is coreClass
        assert manager.classRegistry.modClasses == {}

    def test_locked_registry(self):
        self.create_folder("rain", CLASS_CODE)
        logPath = os.path.join(self.directory, "manager.log")
        manager = self.create_manager("rain", logFilePath=logPath)
        assert manager.enable_mod("rain") == True
        assert manager.classRegistry.lock() == True

        assert manager.disable_mod("rain") == True
        assert manager.classRegistry.get_class("RainDetected") is not None
        with open(logPath, encoding="utf-8") as logFile:
            assert "the registry is locked" in logFile.read()

    def test_call_mod(self):
        path = self.create_folder()
        manager = self.create_manager("weather")
        assert manager.call_mod("weather", "divide", 2) is None
        assert manager.enable_mod("weather") == True
        assert manager.call_mod("weather", "divide", 2) == 5
        for values in (("weather", "unknown"), ("weather", "modName"), ("weather", 1), ("unknown", "divide"), (None, "divide")):
            assert manager.call_mod(*values) is None
        assert manager.enabledModsNames == ["weather"]

        manager.read_events()
        assert manager.call_mod("weather", "divide", 0) is None
        assert (manager.events[-1].modErrorName, manager.events[-1].modAction) == ("ZeroDivisionError", "")
        assert manager.read_events() == [("ModCrashed", "weather")]
        assert manager.enabledModsNames == []
        assert "ZeroDivisionError" in self.read_log(path)
        assert "goodbye" in self.read_log(path)

    def test_crash_mod(self):
        path = self.create_folder("a", SIMPLE_CODE.replace('self.write_log("goodbye")', "raise OSError('second crash')"))
        self.create_folder("b", requiredMods=["a"])
        manager = self.create_manager("a", "b")
        assert manager.crash_mod("a", ValueError("test crash")) == False
        assert manager.enable_mods() == ["a", "b"]
        manager.read_events()

        assert manager.crash_mod("unknown", ValueError()) == False
        assert manager.crash_mod("a", "bad") == False
        assert manager.crash_mod("a", ValueError("test crash")) == True
        assert manager.read_events() == [("ModDisabled", "b"), ("ModCrashed", "a")]
        for text in ("test crash", "second crash"):
            assert text in self.read_log(path)
        assert (manager.get_mod("a").modState, manager.get_mod("b").modState) == ("crashed", "disabled")

        # the user can try again
        assert manager.enable_mod("a") == True

    def test_stop_asked_by_the_user(self):
        self.create_folder("enable", "from classes.mods.mod import Mod\nclass TestedMod(Mod):\n    def on_enable(self):\n        raise KeyboardInterrupt()\n")
        self.create_folder("work", "from classes.mods.mod import Mod\nclass TestedMod(Mod):\n    def on_disable(self):\n        raise KeyboardInterrupt()\n")
        manager = self.create_manager("enable", "work")
        with self.assertRaises(KeyboardInterrupt):
            manager.enable_mod("enable")
        assert manager.enabledModsNames == []
        assert manager.get_mod("enable").modState == "disabled"

        assert manager.enable_mod("work") == True
        for work in (lambda: manager.disable_mod("work"), lambda: manager.call_mod("work", "on_disable"), lambda: manager.crash_mod("work", ValueError())):
            with self.assertRaises(KeyboardInterrupt):
                work()

    def test_methods_of_a_locked_manager(self):
        self.create_folder("weather")
        self.create_folder("clock")
        manager = self.create_manager("weather", "clock")
        assert manager.enable_mod("weather") == True
        manager.read_events()
        manager.lock()

        for name in ("authorize_mod", "revoke_mod_authorization", "enable_mod", "disable_mod", "remove_mod"):
            assert getattr(manager, name)("clock") == False, name
            assert getattr(manager, name)("weather") == False, name
        assert manager.find_mods() == []
        assert manager.enable_mods() == []
        assert manager.disable_mods() == False
        assert manager.add_mod(Mod(modName="new", readOnly=False)) == False
        assert manager.set_class_registry(ClassRegistry()) == False
        assert manager.call_mod("weather", "divide", 0) is None
        assert manager.crash_mod("weather", ValueError()) == False
        assert manager.enabledModsNames == ["weather"]
        assert manager.read_events() == []

    def test_event_methods(self):
        mod = Mod(modName="weather")
        logPath = os.path.join(self.directory, "manager.log")
        manager = ModManager(logFilePath=logPath, sourceName="testSource", readOnly=False)
        assert manager.emit_mod_event("failedEnable", mod, "reason") == True
        assert manager.emit_mod_event("crashed", mod, modErrorName="ValueError") == True
        assert manager.emit_mod_event("notFound", None) == True
        assert manager.emit_mod_event("enabled", mod) == True

        with mock.patch.object(manager, "on_event", side_effect=RuntimeError("bad program")) as onEvent:
            assert manager.emit_mod_event("enabled", mod) == False
            assert onEvent.call_args[0][0].sourceName == "testSource"

        with open(logPath, encoding="utf-8") as logFile:
            lines = logFile.read().splitlines()
        assert len(lines) == 6
        assert "weather (reason)" in lines[0]
        assert ["ERROR" in line for line in lines] == [True, True, True, False, False, True]
        assert "on_event failed: RuntimeError" in lines[5]

        for operation, eventClass in manager.get_event_classes().items():
            assert issubclass(eventClass, Event), operation

    def test_log(self):
        assert ModManager().write_log("message") == False
        logPath = os.path.join(self.directory, "logs", "manager.log")
        manager = ModManager(logFilePath=logPath)
        assert manager.write_log("first message") == True
        with mock.patch.object(LogFileTool, "is_log_rotation_needed", return_value=True):
            assert manager.write_log("second message") == True
        with open(logPath, encoding="utf-8") as logFile:
            assert "first message" not in logFile.read()

        # a file can not be the folder of the log
        assert ModManager(logFilePath=os.path.join(logPath, "manager.log")).write_log("message") == False

    def test_update(self):
        assert self.instance.update({"modsDirectory": "new", "logFilePath": "new.log", "description": "updated", "unknown": 1}) == True
        assert (self.instance.modsDirectory, self.instance.logFilePath, self.instance.description) == ("new", "new.log", "updated")
        assert self.instance.update({"unknown": 1}) == False
        assert self.instance.update("bad") == False
        with self.assertRaises(TypeError):
            self.instance.update({"modsDirectory": 1})
        self.instance.lock()
        assert self.instance.update({"modsDirectory": "locked"}) == False

    def test_to_dict_and_from_dict(self):
        data = self.instance.to_dict()
        assert (data["modsDirectory"], data["logFilePath"]) == ("mods", "mods.log")
        manager = ModManager(readOnly=False)
        assert manager.from_dict(data) == True
        assert manager == self.instance

        for badData in (data | {"modsDirectory": "refused", "logFilePath": 1}, {"modsDirectory": "refused"}, "bad"):
            assert manager.from_dict(badData) == False
            assert manager.modsDirectory == "mods"

        with mock.patch.object(MainClass, "from_dict", return_value=False):
            assert self.instance.from_dict(data) == False
        with mock.patch.object(MainClass, "to_dict", return_value=False):
            assert self.instance.to_dict() == {}

        self.instance.lock()
        assert self.instance.from_dict(data) == False
        manager._modsDirectory = 1
        assert manager.to_dict() == {}

    def test__str__(self):
        text = str(self.instance)
        for part in ("modsDirectory: mods", "logFilePath: mods.log", "modsNames: []", "enabledModsNames: []"):
            assert part in text
        self.instance._modsDirectory = 1
        assert str(self.instance) == NOT_CONFORM_TEXT
