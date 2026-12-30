"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceMetadataEvents.homeAutomationDeviceSourceNameUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceSourceNameUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceSourceNameUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceSourceNameUpdated
    target = HomeAutomationDeviceTarget()
