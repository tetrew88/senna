"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueLifeCycleEvents.homeAutomationDeviceValueInitialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceValueInitialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceValueInitialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceValueInitialized
    target = HomeAutomationDeviceValueTarget()
