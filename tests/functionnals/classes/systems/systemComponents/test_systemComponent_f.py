"""extra import"""
import unittest

"""core imports"""
from classes.systems.systemComponents.systemComponent import *

class Test_systemComponent_f(unittest.TestCase):
    """
        functional testing class of the SystemComponent

            test scenarios:
                transmission_then_clone
                modification_is_found_by_diff
    """

    def setUp(self):
        self.systemComponent = SystemComponent(
            componentName="test component",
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
        received = self.systemComponent

        for number in range(3):
            received = SystemComponent.__init_from_bytes__(received.to_bytes())

        assert received == self.systemComponent
        assert received.checksum == self.systemComponent.checksum

        clone = received.clone(readOnly=False)
        assert isinstance(clone, SystemComponent)
        assert clone.uuid != received.uuid
        assert clone.isConform == True

    def test_scenario_modification_is_found_by_diff(self):
        other = SystemComponent.__init_from_dict__(self.systemComponent.to_dict())
        assert self.systemComponent.diff(other) == {}

        other.systemId = 99
        assert other != self.systemComponent
        assert self.systemComponent.diff(other)["systemId"] == {"old": 7, "new": 99}
