"""extra import"""
import unittest

"""core imports"""
from classes.systems.systemComponents.operatingSystems.operatingSystem import *

class Test_operatingSystem_f(unittest.TestCase):
    """
        functional testing class of the OperatingSystem

            test scenarios:
                transmission_then_clone
                modification_is_found_by_diff
    """

    def setUp(self):
        self.operatingSystem = OperatingSystem(
            componentName="Windows",
            operatingSystemRelease="11",
            operatingSystemVersion="10.0.26100",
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
        received = self.operatingSystem

        for number in range(3):
            received = OperatingSystem.__init_from_bytes__(received.to_bytes())

        assert received == self.operatingSystem
        assert received.checksum == self.operatingSystem.checksum

        clone = received.clone(readOnly=False)
        assert isinstance(clone, OperatingSystem)
        assert clone.uuid != received.uuid
        assert clone.isConform == True

    def test_scenario_modification_is_found_by_diff(self):
        other = OperatingSystem.__init_from_dict__(self.operatingSystem.to_dict())
        assert self.operatingSystem.diff(other) == {}

        other.systemId = 99
        assert other != self.operatingSystem
        assert self.operatingSystem.diff(other)["systemId"] == {"old": 7, "new": 99}
