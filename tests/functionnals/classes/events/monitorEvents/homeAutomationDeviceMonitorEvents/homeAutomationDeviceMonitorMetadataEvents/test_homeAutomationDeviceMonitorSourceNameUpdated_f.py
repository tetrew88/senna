"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.homeAutomationDeviceMonitorEvents.homeAutomationDeviceMonitorMetadataEvents.homeAutomationDeviceMonitorSourceNameUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceMonitorSourceNameUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceMonitorSourceNameUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceMonitorSourceNameUpdated
    target = HomeAutomationDeviceMonitorTarget()
