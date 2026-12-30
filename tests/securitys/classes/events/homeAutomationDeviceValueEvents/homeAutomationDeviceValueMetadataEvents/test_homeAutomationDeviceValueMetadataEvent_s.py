"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueMetadataEvents.homeAutomationDeviceValueMetadataEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceValueMetadataEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceValueMetadataEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceValueMetadataEvent
    target = HomeAutomationDeviceValueTarget()
