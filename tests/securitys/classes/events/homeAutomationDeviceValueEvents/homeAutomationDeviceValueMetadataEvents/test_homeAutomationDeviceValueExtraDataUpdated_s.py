"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueMetadataEvents.homeAutomationDeviceValueExtraDataUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceValueExtraDataUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceValueExtraDataUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceValueExtraDataUpdated
    target = HomeAutomationDeviceValueTarget()
