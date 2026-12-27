"""extra import"""
import unittest

"""core imports"""
from classes.systems.systemComponents.mainSystemComponent import *
from tests.commons.commonSystemComponentTests_f import *

class Test_mainSystemComponent_f(CommonSystemComponentTests_f, unittest.TestCase):
    """
        functional testing class of the MainSystemComponent

            heritage:
                CommonSystemComponentTests_f

            test scenarios:
                transmission_then_clone
                modification_is_found_by_diff
    """

    coreClass = MainSystemComponent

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
        self.instance = self.mainSystemComponent
