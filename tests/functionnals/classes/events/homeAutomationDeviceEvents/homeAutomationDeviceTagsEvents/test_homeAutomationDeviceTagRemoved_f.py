"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceTagsEvents.homeAutomationDeviceTagRemoved import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceTagRemoved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceTagRemoved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceTagRemoved
    target = HomeAutomationDeviceTarget()
