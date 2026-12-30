"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueLifeCycleEvents.homeAutomationDeviceValueCloned import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceValueCloned_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceValueCloned

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceValueCloned
    target = HomeAutomationDeviceValueTarget()
