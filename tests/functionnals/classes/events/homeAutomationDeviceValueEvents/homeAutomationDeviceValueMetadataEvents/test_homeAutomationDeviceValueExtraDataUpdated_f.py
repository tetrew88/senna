"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueMetadataEvents.homeAutomationDeviceValueExtraDataUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceValueExtraDataUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceValueExtraDataUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceValueExtraDataUpdated
    target = HomeAutomationDeviceValueTarget()
