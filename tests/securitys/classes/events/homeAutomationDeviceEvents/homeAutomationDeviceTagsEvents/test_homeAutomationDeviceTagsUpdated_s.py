"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceTagsEvents.homeAutomationDeviceTagsUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceTagsUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceTagsUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceTagsUpdated
    target = HomeAutomationDeviceTarget()
