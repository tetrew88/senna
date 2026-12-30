"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceStorageEvents.homeAutomationDeviceLoaded import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceLoaded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceLoaded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceLoaded
    target = HomeAutomationDeviceTarget()
