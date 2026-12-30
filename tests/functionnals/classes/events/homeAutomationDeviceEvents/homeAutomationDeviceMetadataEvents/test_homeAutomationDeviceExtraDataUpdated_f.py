"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceMetadataEvents.homeAutomationDeviceExtraDataUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceExtraDataUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceExtraDataUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceExtraDataUpdated
    target = HomeAutomationDeviceTarget()
