"""extra import"""
import unittest
from datetime import datetime, timezone
from unittest import mock

"""core imports"""
from classes.systems.mainSystem import *

class Test_mainSystem_f(unittest.TestCase):
    """
        functional testing class of the MainSystem

            test scenarios:
                real_computer
                saved_values_are_kept
                send_to_another_computer
    """

    def setUp(self):
        # false values: the tests give the same result on all the computers
        self.informations = {
            "name": "office-computer",
            "machine": "AMD64",
            "macAddress": "02:00:00:aa:bb:01",
            "ip": "198.51.100.7",
            "bootDatetime": datetime(2026, 1, 1, 8, 0, tzinfo=timezone.utc),
            "datetime": datetime(2026, 1, 1, 10, 0, tzinfo=timezone.utc)
        }

        for tool, methodName, value in [
            (SystemTool, "get_system_informations", self.informations),
            (SystemStockageTool, "get_stockage_paths", ["first/disk", "second/disk"]),
            (ProcessorTool, "get_processor_usage_percentage", 12.5)
        ]:
            toolPatch = mock.patch.object(tool, methodName, return_value=value)
            toolPatch.start()
            self.addCleanup(toolPatch.stop)

        self.mainSystem = MainSystem(id=1, readOnly=False, description="testDescription", timeToLive=60)

    def test_scenario_real_computer(self):
        mock.patch.stopall()

        realSystem = MainSystem()
        assert realSystem.isConform == True
        assert realSystem.systemMachine != ""
        assert realSystem.systemDatetime != None
        assert realSystem.systemComponents["ram"].stockageTotalMemory > 0

        received = MainSystem.__init_from_bytes__(realSystem.to_bytes())
        assert received == realSystem

    def test_scenario_saved_values_are_kept(self):
        savedJson = self.mainSystem.to_json()

        # the computer changed after the save
        self.informations["name"] = "renamed-computer"
        restored = MainSystem.__init_from_json__(savedJson)
        assert restored.systemName == "office-computer"
        assert restored == self.mainSystem

        assert restored.refresh() == True
        assert restored.systemName == "renamed-computer"

    def test_scenario_send_to_another_computer(self):
        # the other computer keeps the informations in a simple System
        receivedSystem = System.__init_from_dict__(self.mainSystem.to_dict())
        assert type(receivedSystem) == System
        assert receivedSystem.systemName == "office-computer"
        assert receivedSystem.isConform == True
        assert list(receivedSystem.systemComponents.keys()) == ["processor", "operatingSystem", "ram", "stockages"]
