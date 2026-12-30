"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceMetadataEvents.homeAutomationDeviceDescriptionUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceDescriptionUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceDescriptionUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceDescriptionUpdated
    target = HomeAutomationDeviceTarget()
