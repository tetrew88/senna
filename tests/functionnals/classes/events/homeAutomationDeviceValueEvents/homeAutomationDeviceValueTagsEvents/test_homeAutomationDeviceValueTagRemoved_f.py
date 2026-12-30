"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueTagsEvents.homeAutomationDeviceValueTagRemoved import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceValueTagRemoved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceValueTagRemoved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceValueTagRemoved
    target = HomeAutomationDeviceValueTarget()
