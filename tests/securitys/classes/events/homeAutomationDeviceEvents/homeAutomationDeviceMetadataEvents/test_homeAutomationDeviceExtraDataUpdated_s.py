"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceMetadataEvents.homeAutomationDeviceExtraDataUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceExtraDataUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceExtraDataUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceExtraDataUpdated
    target = HomeAutomationDeviceTarget()
