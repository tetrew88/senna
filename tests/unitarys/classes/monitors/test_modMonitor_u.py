"""extra import"""
import os
import shutil
import unittest
from unittest import mock

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorOperationErrors.failedCheckMods import FailedCheckMods
from classes.events.monitorEvents.modMonitorEvents.modMonitorOperationEvents.modMonitorStarted import ModMonitorStarted
from classes.events.monitorEvents.modMonitorEvents.modMonitorOperationEvents.modMonitorStopped import ModMonitorStopped
from classes.monitors.modMonitor import *
from tests.commons.commonClassTests_u import *
from tests.commons.testHelpers.testMods import *

class Test_modMonitor_u(ModTests, CommonClassTests_u, unittest.TestCase):
    """
        testing class of the ModMonitor

            heritage:
                ModTests
                CommonClassTests_u

            attributes:
                manager: manager of the watched mods, it keeps its own events
                monitor: class to test, the checks are done by the tests: it is not started in the background
                events: events received by the on_event of the monitor

            test list (in addition to the inherited tests):
                class conformity
                creation
                properties
                set_mod_manager
                monitor without manager
                new mod
                changed mod
                mod read while it is written
                mod changed after the event
                mod known before the start of the monitor
                unchanged files
                authorization by the user
                enabled mod whose files change
                enabled mod removed by another thread
                crashed mod
                removed mod
                enabled mod removed
                name used by two mods
                renamed mod
                error on a mod
                mod removed by on_event
                locked monitor and locked manager
                start and stop
                event text and log level
                to_dict and from_dict
                __str__
    """

    coreClass = ModMonitor

    def setUp(self):
        ModTests.setUp(self)
        self.manager = self.create_manager()
        self.monitor = ModMonitor(monitorName="testMonitor", monitorInterval=60, id=1, readOnly=False, description="testDescription")
        self.instance = self.monitor
        assert self.monitor.set_mod_manager(self.manager) == True
        self.events = []
        self.monitor.on_event = self.events.append

    def take_events(self):
        """
            method used for get the new events, then forget them

                return:
                    list of tuple (class of the event, name of the mod)
        """
        events = [(type(event), event.targetModName) for event in self.events]
        self.events.clear()

        return events

    def change_code(self, path: str, code: str):
        """
            method used for change the code of a mod
        """
        self.write_file(os.path.join(path, BASIC_MOD_START_FILE), code)

    def test_class_conformity(self):
        assert isinstance(self.monitor, Monitor) == True

    def test_creation(self):
        monitor = ModMonitor()
        assert monitor.modManager is None
        assert monitor.monitorInterval == MONITOR_INTERVAL
        assert (monitor.className, monitor.classType) == ("ModMonitor", "ModMonitor")
        assert monitor.get_unauthorized_mods() == []

        for values in ({"monitorName": 1}, {"monitorInterval": 0}):
            with self.assertRaises(TypeError):
                ModMonitor(**values)

    def test_properties(self):
        self.authorize_folder(self.create_folder("weather"))
        self.create_folder("garden")
        self.monitor.check()
        assert self.manager.enable_mod("weather") == True
        assert self.monitor.modManager is self.manager
        assert (self.monitor.monitorModCount, self.monitor.monitorEnabledModCount) == (2, 1)

        for name in ("modManager", "monitorModCount", "monitorEnabledModCount"):
            with self.assertRaises(PermissionError):
                setattr(self.monitor, name, None)

    def test_set_mod_manager(self):
        self.create_folder("weather")
        self.monitor.check()
        assert self.take_events() == [(ModDiscovered, "weather")]

        for refused in (None, "manager", ModManager()):
            assert self.monitor.set_mod_manager(refused) == False
        assert self.monitor.modManager is self.manager

        # the mods of the new manager are new for the monitor
        assert self.monitor.set_mod_manager(self.create_manager()) == True
        self.monitor.check()
        assert self.take_events() == [(ModDiscovered, "weather")]

        self.monitor.lock()
        assert self.monitor.set_mod_manager(self.manager) == False

    def test_monitor_without_manager(self):
        monitor = ModMonitor(readOnly=False)
        assert monitor.check() == False
        assert monitor.find_mods() == []
        assert monitor.find_removed_mods() == []
        assert monitor.check_mods() == True
        assert monitor.check_mod("weather") == False
        assert (monitor.monitorModCount, monitor.monitorEnabledModCount) == (0, 0)

    def test_new_mod(self):
        path = self.create_folder("weather")
        assert self.monitor.check() == False
        assert self.take_events() == [(ModDiscovered, "weather")]
        assert self.monitor.get_unauthorized_mods() == ["weather"]
        assert self.monitor.check_mod("unknown") == False

        # the same content is signaled only one time
        assert self.monitor.check() == False
        assert self.events == []

        # a new content is signaled again, and read by the manager
        self.change_code(path, CLASS_CODE)
        assert self.monitor.check() == False
        assert self.monitor.check() == False
        assert self.take_events() == [(ModDiscovered, "weather")]
        assert self.manager.get_mod("weather").modChecksum == ModTool.get_mod_checksum(path)
        assert self.manager.enabledModsNames == []

    def test_changed_mod(self):
        path = self.create_folder("weather")
        self.authorize_folder(path)
        assert self.monitor.check() == True
        assert self.events == []

        self.change_code(path, CLASS_CODE)
        assert self.monitor.check() == False
        assert self.monitor.check() == False
        assert self.take_events() == [(ModFilesChanged, "weather")]
        assert self.monitor.get_unauthorized_mods() == ["weather"]

    def test_mod_read_while_it_is_written(self):
        path = self.create_folder("weather")
        self.authorize_folder(path)
        assert self.monitor.check() == True
        findMods = self.manager.find_mods

        def find_then_write():
            # the end of the file is written after the reading of the manager, before the one of the monitor
            names = findMods()
            self.change_code(path, CLASS_CODE)
            return names

        def accept(event):
            self.manager.authorize_mod("weather", self.manager.get_mod("weather").modChecksum)

        self.monitor.on_event = accept
        self.change_code(path, "")

        with mock.patch.object(self.manager, "find_mods", find_then_write):
            assert self.monitor.check() == False

        # the first content was accepted, not the complete one: it is signaled again
        for number in range(2):
            self.monitor.check()

        assert self.monitor.check() == True
        assert ModTool.get_authorized_checksum(path) == ModTool.get_mod_checksum(path)

    def test_mod_changed_after_the_event(self):
        path = self.create_folder("weather")
        self.authorize_folder(path)
        assert self.monitor.check() == True
        self.change_code(path, "")
        assert self.monitor.check() == False
        assert self.take_events() == [(ModFilesChanged, "weather")]

        # the user never authorizes by accident a content that he did not see
        shownChecksum = self.manager.get_mod("weather").modChecksum
        self.change_code(path, CLASS_CODE)
        assert self.monitor.check() == False
        assert self.take_events() == [(ModFilesChanged, "weather")]
        assert self.manager.authorize_mod("weather", shownChecksum) == False
        assert self.monitor.get_unauthorized_mods() == ["weather"]

    def test_mod_known_before_the_monitor(self):
        # authorized during the previous use of senna, then changed while senna was stopped
        path = self.create_folder("weather")
        self.authorize_folder(path)
        self.change_code(path, CLASS_CODE)
        assert self.monitor.check() == False
        assert self.take_events() == [(ModFilesChanged, "weather")]

    def test_unchanged_files(self):
        self.authorize_folder(self.create_folder("weather"))
        assert self.monitor.check() == True

        with mock.patch.object(ModTool, "get_mod_checksum", side_effect=AssertionError), mock.patch.object(self.manager, "find_mods", side_effect=AssertionError):
            assert self.monitor.check() == True

    def test_authorization_by_the_user(self):
        path = self.create_folder("weather")
        self.monitor.check()
        shownChecksum = self.manager.get_mod("weather").modChecksum
        self.take_events()

        # the files change after they were shown to the user, and the monitor reads them again
        self.change_code(path, CLASS_CODE)
        self.monitor.check()
        assert self.take_events() == [(ModDiscovered, "weather")]
        assert self.manager.authorize_mod("weather", shownChecksum) == False
        assert self.manager.authorize_mod("weather", self.manager.get_mod("weather").modChecksum) == True
        assert self.monitor.check() == True

        # the manager already tells it
        assert self.manager.revoke_mod_authorization("weather") == True
        assert self.monitor.check() == False
        assert self.events == []
        assert self.manager.read_events() == [("FailedAuthorizeMod", "weather"), ("ModAuthorized", "weather"), ("ModAuthorizationRevoked", "weather")]

    def test_enabled_mod_whose_files_change(self):
        path = self.create_folder("weather")
        self.authorize_folder(path)
        self.monitor.check()
        assert self.manager.enable_mod("weather") == True
        oldChecksum = self.manager.get_mod("weather").modChecksum

        # it continues with its old code, its informations do not change
        self.change_code(path, CLASS_CODE)
        assert self.monitor.check() == False
        assert self.take_events() == [(ModFilesChanged, "weather")]
        assert self.manager.enabledModsNames == ["weather"]
        assert self.manager.get_mod("weather").modChecksum == oldChecksum

        # read again when it is disabled
        assert self.manager.disable_mod("weather") == True
        assert self.monitor.check() == False
        assert self.manager.get_mod("weather").modChecksum == ModTool.get_mod_checksum(path)
        assert self.manager.enable_mod("weather") == False

    def test_enabled_mod_removed_by_another_thread(self):
        self.authorize_folder(self.create_folder("weather"))
        self.monitor.check()
        assert self.manager.enable_mod("weather") == True

        with mock.patch.object(self.manager, "get_mod", return_value=None):
            assert self.monitor.is_search_needed() == False
            assert self.monitor.find_removed_mods() == []

    def test_crashed_mod(self):
        self.authorize_folder(self.create_folder("weather"))
        assert self.monitor.check() == True
        assert self.manager.enable_mod("weather") == True
        self.manager.call_mod("weather", "divide", 0)
        assert self.manager.get_mod("weather").modState == MOD_CRASHED

        # signaled one time, and never enabled again
        for number in range(3):
            assert self.monitor.check() == False
        assert [(type(event), event.targetModName, event.modErrorName) for event in self.events] == [(ModCrashed, "weather", "ZeroDivisionError")]
        assert self.events[0] is self.manager.get_last_crash("weather")
        assert self.manager.enabledModsNames == []
        self.events.clear()

        # enabled by the user, then another crash
        assert self.manager.enable_mod("weather") == True
        assert self.monitor.check() == True
        self.manager.call_mod("weather", "divide", 0)
        assert self.manager.enable_mod("weather") == True
        assert self.monitor.check() == True
        assert self.take_events() == [(ModCrashed, "weather")]

    def test_removed_mod(self):
        path = self.create_folder("weather")
        self.monitor.check()
        self.take_events()
        shutil.rmtree(path)
        assert self.monitor.check() == True
        assert self.monitor.check() == True
        assert self.take_events() == [(ModRemoved, "weather")]
        assert self.manager.modsNames == []
        assert self.monitor.get_unauthorized_mods() == []

        # the folder comes back: it is a new mod
        self.create_folder("weather")
        self.monitor.check()
        assert self.take_events() == [(ModDiscovered, "weather")]

    def test_enabled_mod_removed(self):
        path = self.create_folder("weather")
        self.authorize_folder(path)
        self.monitor.check()
        assert self.manager.enable_mod("weather") == True

        # the folder disappears, comes back, then disappears again
        otherPath = os.path.join(self.directory, "other")
        for number in range(2):
            os.rename(path, otherPath)
            assert self.monitor.check() == False
            assert self.monitor.check() == False
            assert self.take_events() == [(ModRemoved, "weather")]
            assert self.monitor.check_mod("weather") == False

            if number == 0:
                os.rename(otherPath, path)
                assert self.monitor.check() == True
                assert self.events == []

        # removed when it is disabled, without another event
        assert self.manager.enabledModsNames == ["weather"]
        assert self.manager.disable_mod("weather") == True
        assert self.monitor.check() == True
        assert self.manager.modsNames == []
        assert self.events == []

    def test_name_used_by_two_mods(self):
        path = self.create_folder("weather")
        self.write_file(os.path.join(self.create_folder("weather2"), MOD_SHEET_FILE_NAME), json.dumps({"name": "weather"}))
        for number in range(3):
            self.monitor.check()

        # the refusal is signaled by the manager, only one time
        assert self.manager.read_events() == [("FailedRegisterMod", "weather")]
        assert self.take_events() == [(ModDiscovered, "weather")]

        # the name is free again
        shutil.rmtree(path)
        self.monitor.check()
        assert self.take_events() == [(ModRemoved, "weather"), (ModDiscovered, "weather")]
        assert self.manager.get_mod("weather").modDirectory == os.path.join(self.modsDirectory, "weather2")

    def test_renamed_mod(self):
        path = self.create_folder("weather")
        self.authorize_folder(path)
        self.monitor.check()
        self.write_file(os.path.join(path, MOD_SHEET_FILE_NAME), json.dumps({"name": "sky"}))
        assert self.monitor.check() == False
        assert self.take_events() == [(ModFilesChanged, "sky")]
        assert self.manager.modsNames == ["sky"]
        assert self.monitor.get_unauthorized_mods() == ["sky"]

    def test_error_on_a_mod(self):
        self.create_folder("garden")
        self.create_folder("weather")
        checkMod = self.monitor.check_mod

        def check_with_error(name: str):
            if name == "garden":
                raise ValueError("secret")
            return checkMod(name)

        self.monitor.check_mod = check_with_error
        assert self.monitor.check() == False
        assert [type(event) for event in self.events] == [FailedCheckMods, ModDiscovered]
        assert self.events[0].subEvent == "garden: ValueError"

    def test_mod_removed_by_on_event(self):
        self.create_folder("first")
        self.create_folder("second")

        def remove_all(event):
            for name in self.manager.modsNames:
                self.manager.remove_mod(name)

        self.monitor.on_event = remove_all
        assert self.monitor.check() == False
        assert self.manager.modsNames == []

    def test_locked_monitor_and_locked_manager(self):
        path = self.create_folder("weather")
        self.authorize_folder(path)
        self.monitor.check()

        # a locked monitor continues its checks
        self.monitor.lock()
        self.change_code(path, CLASS_CODE)
        assert self.monitor.check() == False
        assert self.take_events() == [(ModFilesChanged, "weather")]

        # a locked manager does not take the new mods, they are found when it is unlocked
        self.manager.lock()
        self.create_folder("garden")
        self.monitor.check()
        assert self.events == []
        self.manager.unlock()
        self.monitor.check()
        assert self.take_events() == [(ModDiscovered, "garden")]

    def test_start_and_stop(self):
        assert self.monitor.start() == True
        assert self.monitor.stop() == True
        assert [type(event) for event in self.events] == [ModMonitorStarted, ModMonitorStopped]

    def test_event_text_and_log_level(self):
        for event, text, level in [
            (ModDiscovered(targetModName="weather"), "mod discovered: weather", "INFO"),
            (ModFilesChanged(targetModName="weather"), "mod files changed: weather", "WARNING"),
            (ModRemoved(targetModName="weather"), "mod removed: weather", "INFO"),
            (ModCrashed(targetModName="weather", modErrorName="KeyError"), "mod crashed: weather (KeyError)", "ERROR"),
            (ModCrashed(targetModName="weather"), "mod crashed: weather", "ERROR"),
            (FailedCheckMods(subEvent="weather: ValueError"), "failed check mods: weather: ValueError", "ERROR"),
        ]:
            assert self.monitor.get_event_text(event) == text
            assert self.monitor.get_event_log_level(event) == level

    def test_to_dict_and_from_dict(self):
        data = self.monitor.to_dict()
        assert data["monitorName"] == "testMonitor"
        loaded = ModMonitor.__init_from_dict__(data)
        assert loaded.monitorName == "testMonitor"
        assert loaded.modManager is None

    def test__str__(self):
        self.create_folder("weather")
        self.monitor.check()
        assert "monitorModCount: 1" in str(self.monitor)
        assert "monitorEnabledModCount: 0" in str(self.monitor)
        self.monitor._monitorName = 1
        assert str(self.monitor) == NOT_CONFORM_TEXT
