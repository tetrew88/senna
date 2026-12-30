"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueMetadataEvents.homeAutomationDeviceValueSourceNameUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceValueSourceNameUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceValueSourceNameUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceValueSourceNameUpdated
    target = HomeAutomationDeviceValueTarget()
