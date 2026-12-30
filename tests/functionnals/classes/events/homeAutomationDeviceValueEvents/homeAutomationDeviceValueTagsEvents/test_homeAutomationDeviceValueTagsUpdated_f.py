"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueTagsEvents.homeAutomationDeviceValueTagsUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceValueTagsUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceValueTagsUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceValueTagsUpdated
    target = HomeAutomationDeviceValueTarget()
