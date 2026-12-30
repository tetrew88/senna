"""extra import"""
import os
import time
import unittest

"""core imports"""
from classes.monitors.modMonitor import *
from classes.tools.fileTools.logFileTools.logFileTool import LogFileTool
from tests.commons.testHelpers.testMods import *

class Test_modMonitor_f(ModTests, unittest.TestCase):
    """
        functional testing class of the ModMonitor

            heritage:
                ModTests

            test scenarios:
                1. In the background: the user adds a mod during the work of senna, accepts it, it crashes, then the user corrects it
                2. senna starts again: the mod changed while senna was stopped is signaled, the other one is enabled
    """

    def wait_until(self, condition, timeout: float = 30):
        """
            method used for wait until a condition is true
        """
        startTime = time.monotonic()

        while condition() == False and time.monotonic() - startTime < timeout:
            time.sleep(0.02)

        return condition()

    def test_scenario_life_of_a_mod(self):
        manager = self.create_manager()

        class HomeMonitor(ModMonitor):
            """
                example of program: the user accepts immediately the new mods and the corrected ones
            """
            def on_event(self, event):
                if isinstance(event, (ModDiscovered, ModFilesChanged)):
                    name = event.targetModName
                    self.modManager.authorize_mod(name, self.modManager.get_mod(name).modChecksum)
                    self.modManager.enable_mod(name)

        # finished elsewhere then moved: the monitor never sees a mod which is not completely copied
        path = self.create_folder("weather")
        waitingPath = os.path.join(self.directory, "weather")
        os.rename(path, waitingPath)

        monitor = HomeMonitor(monitorName="mods", monitorInterval=0.05, logFilePath=os.path.join(self.directory, "logs", "monitor.log"), readOnly=False)
        assert monitor.set_mod_manager(manager) == True
        self.addCleanup(monitor.stop)
        assert monitor.start() == True
        os.rename(waitingPath, path)
        assert self.wait_until(lambda: manager.enabledModsNames == ["weather"]) == True

        # crash: senna continues, the mod stays disabled
        manager.call_mod("weather", "divide", 0)
        checkCount = monitor.monitorCheckCount
        assert self.wait_until(lambda: monitor.monitorCheckCount >= checkCount + 3) == True
        assert manager.enabledModsNames == []

        # corrected by the user
        self.write_file(os.path.join(path, BASIC_MOD_START_FILE), SIMPLE_CODE.replace("10 / number", "0"))
        assert self.wait_until(lambda: manager.enabledModsNames == ["weather"]) == True
        assert manager.call_mod("weather", "divide", 0) == 0
        assert monitor.stop() == True

        # a file read while it is written is signaled two times: the same text can be repeated
        messages = []

        for entry in LogFileTool.read_log_entries(monitor.logFilePath):
            if messages == [] or messages[-1] != entry["message"]:
                messages.append(entry["message"])

        assert messages == [
            "mod monitor started", "mod discovered: weather", "mod crashed: weather (ZeroDivisionError)",
            "mod files changed: weather", "mod monitor stopped"
        ]

    def test_scenario_senna_starts_again(self):
        weatherPath = self.create_folder("weather")
        self.create_folder("garden")
        manager = self.create_manager("weather", "garden")
        assert manager.enable_mod("weather") and manager.enable_mod("garden")
        manager.disable_mods()
        self.write_file(os.path.join(weatherPath, "other.py"), "")

        newManager = self.create_manager()
        newManager.enable_mods()
        assert newManager.enabledModsNames == ["garden"]
        events = []
        monitor = ModMonitor(readOnly=False)
        monitor.on_event = events.append
        assert monitor.set_mod_manager(newManager) == True
        assert monitor.check() == False
        assert [(type(event), event.targetModName) for event in events] == [(ModFilesChanged, "weather")]
