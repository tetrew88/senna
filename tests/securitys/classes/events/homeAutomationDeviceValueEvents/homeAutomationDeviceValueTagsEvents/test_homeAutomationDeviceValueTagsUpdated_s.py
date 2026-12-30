"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueTagsEvents.homeAutomationDeviceValueTagsUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceValueTagsUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceValueTagsUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceValueTagsUpdated
    target = HomeAutomationDeviceValueTarget()
