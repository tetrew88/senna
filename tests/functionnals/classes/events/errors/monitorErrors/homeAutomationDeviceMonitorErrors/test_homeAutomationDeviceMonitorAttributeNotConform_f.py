"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.homeAutomationDeviceMonitorErrors.homeAutomationDeviceMonitorAttributeNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceMonitorAttributeNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceMonitorAttributeNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceMonitorAttributeNotConform
    target = HomeAutomationDeviceMonitorTarget()
