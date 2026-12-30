"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueMetadataEvents.homeAutomationDeviceValueDescriptionUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceValueDescriptionUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceValueDescriptionUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceValueDescriptionUpdated
    target = HomeAutomationDeviceValueTarget()
