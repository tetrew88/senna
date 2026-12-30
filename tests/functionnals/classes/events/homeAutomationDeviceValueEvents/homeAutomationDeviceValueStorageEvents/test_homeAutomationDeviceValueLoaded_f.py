"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueStorageEvents.homeAutomationDeviceValueLoaded import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceValueLoaded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceValueLoaded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceValueLoaded
    target = HomeAutomationDeviceValueTarget()
