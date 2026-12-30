"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceTagsEvents.homeAutomationDeviceTagAdded import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceTagAdded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceTagAdded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceTagAdded
    target = HomeAutomationDeviceTarget()
