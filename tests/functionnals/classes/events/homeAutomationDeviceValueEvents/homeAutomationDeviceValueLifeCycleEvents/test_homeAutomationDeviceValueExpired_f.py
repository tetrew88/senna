"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueLifeCycleEvents.homeAutomationDeviceValueExpired import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceValueExpired_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceValueExpired

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceValueExpired
    target = HomeAutomationDeviceValueTarget()
