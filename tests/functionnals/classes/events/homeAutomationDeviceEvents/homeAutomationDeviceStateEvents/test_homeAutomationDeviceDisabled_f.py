"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceStateEvents.homeAutomationDeviceDisabled import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceDisabled_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceDisabled

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceDisabled
    target = HomeAutomationDeviceTarget()
