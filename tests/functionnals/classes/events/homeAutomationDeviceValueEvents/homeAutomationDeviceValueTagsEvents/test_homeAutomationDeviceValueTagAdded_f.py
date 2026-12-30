"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueTagsEvents.homeAutomationDeviceValueTagAdded import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceValueTagAdded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceValueTagAdded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceValueTagAdded
    target = HomeAutomationDeviceValueTarget()
