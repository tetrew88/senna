"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.homeAutomationDeviceMonitorEvents.homeAutomationDeviceMonitorMetadataEvents.homeAutomationDeviceMonitorDescriptionUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceMonitorDescriptionUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceMonitorDescriptionUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceMonitorDescriptionUpdated
    target = HomeAutomationDeviceMonitorTarget()
    mothers = (MonitorDescriptionUpdated, HomeAutomationDeviceMonitorMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "description",
        "eventType": "homeAutomationDeviceMonitorMetadataEvent",
        "event": "home automation device monitor description updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device monitor description updated event",
        "classDescription": "class contained all basic information/functinality of a home automation device monitor description updated event"
    }
