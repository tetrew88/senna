"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueMetadataEvents.homeAutomationDeviceValueIdentityUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceValueIdentityUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceValueIdentityUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceValueIdentityUpdated
    target = HomeAutomationDeviceValueTarget()
