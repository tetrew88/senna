"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueLifeCycleEvents.homeAutomationDeviceValueUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceValueUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceValueUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceValueUpdated
    target = HomeAutomationDeviceValueTarget()
