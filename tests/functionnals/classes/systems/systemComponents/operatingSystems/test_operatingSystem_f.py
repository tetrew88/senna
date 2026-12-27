"""extra import"""
import unittest

"""core imports"""
from classes.systems.systemComponents.operatingSystems.operatingSystem import *
from tests.commons.commonSystemComponentTests_f import *

class Test_operatingSystem_f(CommonSystemComponentTests_f, unittest.TestCase):
    """
        functional testing class of the OperatingSystem

            heritage:
                CommonSystemComponentTests_f

            test scenarios:
                transmission_then_clone
                modification_is_found_by_diff
    """

    coreClass = OperatingSystem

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
        self.instance = self.operatingSystem
