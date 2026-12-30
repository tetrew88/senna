"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceMetadataEvents.homeAutomationDeviceDescriptionUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceDescriptionUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceDescriptionUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceDescriptionUpdated
    target = HomeAutomationDeviceTarget()
