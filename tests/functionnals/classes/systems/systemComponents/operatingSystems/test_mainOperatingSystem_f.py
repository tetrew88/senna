"""extra import"""
import unittest
from unittest import mock

"""core imports"""
from classes.systems.systemComponents.operatingSystems.mainOperatingSystem import *

class Test_mainOperatingSystem_f(unittest.TestCase):
    """
        functional testing class of the MainOperatingSystem

            test scenarios:
                transmission_then_clone
                modification_is_found_by_diff
                saved_values_are_kept
                real_computer
    """

    def setUp(self):
        # false values: the tests give the same result on all the computers
        toolPatch = mock.patch.object(OperatingSystemTool, "get_operating_system_informations", return_value={"name": "Windows", "release": "11", "version": "10.0.26100"})
        self.toolMethod = toolPatch.start()
        self.addCleanup(toolPatch.stop)

        self.mainOperatingSystem = MainOperatingSystem(
            systemId=7,
            id=1,
            readOnly=False,
            description="testDescription",
            extraData={"key": "value"},
            tags=["testTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    def test_scenario_transmission_then_clone(self):
        received = self.mainOperatingSystem

        for number in range(3):
            received = MainOperatingSystem.__init_from_bytes__(received.to_bytes())

        assert received == self.mainOperatingSystem
        assert received.checksum == self.mainOperatingSystem.checksum

        clone = received.clone(readOnly=False)
        assert isinstance(clone, MainOperatingSystem)
        assert clone.uuid != received.uuid
        assert clone.isConform == True

    def test_scenario_modification_is_found_by_diff(self):
        other = MainOperatingSystem.__init_from_dict__(self.mainOperatingSystem.to_dict())
        assert self.mainOperatingSystem.diff(other) == {}

        other.systemId = 99
        assert other != self.mainOperatingSystem
        assert self.mainOperatingSystem.diff(other)["systemId"] == {"old": 7, "new": 99}

    def test_scenario_saved_values_are_kept(self):
        savedJson = self.mainOperatingSystem.to_json()

        # the computer changed after the save
        self.toolMethod.return_value = {"name": "Linux", "release": "12", "version": "12.0.1"}
        restored = MainOperatingSystem.__init_from_json__(savedJson)
        assert restored.componentName == "Windows"
        assert restored.operatingSystemRelease == "11"
        assert restored.operatingSystemVersion == "10.0.26100"

        assert restored.refresh() == True
        assert restored.componentName == "Linux"
        assert restored.operatingSystemRelease == "12"
        assert restored.operatingSystemVersion == "12.0.1"

    def test_scenario_real_computer(self):
        self.toolMethod.side_effect = None
        mock.patch.stopall()

        realComponent = MainOperatingSystem()
        assert realComponent.isConform == True
        assert realComponent == MainOperatingSystem.__init_from_bytes__(realComponent.to_bytes())
