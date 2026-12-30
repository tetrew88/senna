"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.homeAutomationDeviceMonitorEvents.homeAutomationDeviceMonitorMetadataEvents.homeAutomationDeviceMonitorIdentityUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceMonitorIdentityUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceMonitorIdentityUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceMonitorIdentityUpdated
    target = HomeAutomationDeviceMonitorTarget()
    mothers = (MonitorIdentityUpdated, HomeAutomationDeviceMonitorMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "identity",
        "eventType": "homeAutomationDeviceMonitorMetadataEvent",
        "event": "home automation device monitor identity updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device monitor identity updated event",
        "classDescription": "class contained all basic information/functinality of a home automation device monitor identity updated event"
    }
