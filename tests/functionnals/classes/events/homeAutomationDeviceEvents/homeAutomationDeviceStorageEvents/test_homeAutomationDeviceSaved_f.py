"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceStorageEvents.homeAutomationDeviceSaved import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceSaved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceSaved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceSaved
    target = HomeAutomationDeviceTarget()
