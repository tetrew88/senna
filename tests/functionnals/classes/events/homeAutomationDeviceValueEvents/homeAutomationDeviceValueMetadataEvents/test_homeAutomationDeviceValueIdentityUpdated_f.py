"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueMetadataEvents.homeAutomationDeviceValueIdentityUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceValueIdentityUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceValueIdentityUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceValueIdentityUpdated
    target = HomeAutomationDeviceValueTarget()
