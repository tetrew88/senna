"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceMetadataEvents.homeAutomationDeviceMetadataEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceMetadataEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceMetadataEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceMetadataEvent
    target = HomeAutomationDeviceTarget()
