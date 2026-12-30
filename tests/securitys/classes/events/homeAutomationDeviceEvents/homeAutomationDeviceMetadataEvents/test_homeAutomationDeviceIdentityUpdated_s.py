"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceMetadataEvents.homeAutomationDeviceIdentityUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceIdentityUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceIdentityUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceIdentityUpdated
    target = HomeAutomationDeviceTarget()
