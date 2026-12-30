"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceTagsEvents.homeAutomationDeviceTagsUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceTagsUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceTagsUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceTagsUpdated
    target = HomeAutomationDeviceTarget()
