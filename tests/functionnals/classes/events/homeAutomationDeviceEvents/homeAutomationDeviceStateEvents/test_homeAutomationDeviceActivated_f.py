"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceStateEvents.homeAutomationDeviceActivated import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceActivated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceActivated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceActivated
    target = HomeAutomationDeviceTarget()
