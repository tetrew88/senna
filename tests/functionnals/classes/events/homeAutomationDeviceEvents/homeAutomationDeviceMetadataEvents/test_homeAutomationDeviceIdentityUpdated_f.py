"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceMetadataEvents.homeAutomationDeviceIdentityUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceIdentityUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceIdentityUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceIdentityUpdated
    target = HomeAutomationDeviceTarget()
