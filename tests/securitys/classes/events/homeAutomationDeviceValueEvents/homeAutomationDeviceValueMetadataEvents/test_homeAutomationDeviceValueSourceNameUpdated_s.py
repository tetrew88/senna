"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueMetadataEvents.homeAutomationDeviceValueSourceNameUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceValueSourceNameUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceValueSourceNameUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceValueSourceNameUpdated
    target = HomeAutomationDeviceValueTarget()
