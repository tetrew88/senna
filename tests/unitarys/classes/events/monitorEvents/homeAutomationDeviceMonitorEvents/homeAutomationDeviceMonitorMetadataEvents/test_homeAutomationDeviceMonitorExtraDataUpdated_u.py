"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.homeAutomationDeviceMonitorEvents.homeAutomationDeviceMonitorMetadataEvents.homeAutomationDeviceMonitorExtraDataUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceMonitorExtraDataUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceMonitorExtraDataUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceMonitorExtraDataUpdated
    target = HomeAutomationDeviceMonitorTarget()
    mothers = (MonitorExtraDataUpdated, HomeAutomationDeviceMonitorMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "extraData",
        "eventType": "homeAutomationDeviceMonitorMetadataEvent",
        "event": "home automation device monitor extra data updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device monitor extra data updated event",
        "classDescription": "class contained all basic information/functinality of a home automation device monitor extra data updated event"
    }
