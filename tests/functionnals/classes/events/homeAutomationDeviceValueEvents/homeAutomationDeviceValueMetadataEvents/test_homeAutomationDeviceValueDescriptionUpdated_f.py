"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueMetadataEvents.homeAutomationDeviceValueDescriptionUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceValueDescriptionUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceValueDescriptionUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceValueDescriptionUpdated
    target = HomeAutomationDeviceValueTarget()
