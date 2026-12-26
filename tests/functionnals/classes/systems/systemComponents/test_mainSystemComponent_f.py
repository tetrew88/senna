"""extra import"""
import unittest

"""core imports"""
from classes.systems.systemComponents.mainSystemComponent import *

class Test_mainSystemComponent_f(unittest.TestCase):
    """
        functional testing class of the MainSystemComponent

            test scenarios:
                transmission_then_clone
                modification_is_found_by_diff
    """

    def setUp(self):
        self.mainSystemComponent = MainSystemComponent(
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
        received = self.mainSystemComponent

        for number in range(3):
            received = MainSystemComponent.__init_from_bytes__(received.to_bytes())

        assert received == self.mainSystemComponent
        assert received.checksum == self.mainSystemComponent.checksum

        clone = received.clone(readOnly=False)
        assert isinstance(clone, MainSystemComponent)
        assert clone.uuid != received.uuid
        assert clone.isConform == True

    def test_scenario_modification_is_found_by_diff(self):
        other = MainSystemComponent.__init_from_dict__(self.mainSystemComponent.to_dict())
        assert self.mainSystemComponent.diff(other) == {}

        other.systemId = 99
        assert other != self.mainSystemComponent
        assert self.mainSystemComponent.diff(other)["systemId"] == {"old": 7, "new": 99}
