"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceMetadataEvents.homeAutomationDeviceSourceNameUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceSourceNameUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceSourceNameUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceSourceNameUpdated
    target = HomeAutomationDeviceTarget()
