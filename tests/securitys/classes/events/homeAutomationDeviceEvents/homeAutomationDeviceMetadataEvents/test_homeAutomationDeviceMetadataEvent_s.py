"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceMetadataEvents.homeAutomationDeviceMetadataEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceMetadataEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceMetadataEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceMetadataEvent
    target = HomeAutomationDeviceTarget()
