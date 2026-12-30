"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueMetadataEvents.homeAutomationDeviceValueMetadataEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceValueMetadataEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceValueMetadataEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceValueMetadataEvent
    target = HomeAutomationDeviceValueTarget()
