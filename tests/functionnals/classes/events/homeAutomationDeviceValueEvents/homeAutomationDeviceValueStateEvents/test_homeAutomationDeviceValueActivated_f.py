"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueStateEvents.homeAutomationDeviceValueActivated import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceValueActivated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceValueActivated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceValueActivated
    target = HomeAutomationDeviceValueTarget()
