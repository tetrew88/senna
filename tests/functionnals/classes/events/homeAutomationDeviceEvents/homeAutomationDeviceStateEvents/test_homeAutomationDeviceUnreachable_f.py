"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceStateEvents.homeAutomationDeviceUnreachable import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceUnreachable_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceUnreachable

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceUnreachable
    target = HomeAutomationDeviceTarget()
