"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.homeAutomationDeviceMonitorErrors.homeAutomationDeviceMonitorMetadataErrors.homeAutomationDeviceMonitorMetadataError import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceMonitorMetadataError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceMonitorMetadataError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceMonitorMetadataError
    target = HomeAutomationDeviceMonitorTarget()
    mothers = (MonitorMetadataError, HomeAutomationDeviceMonitorError)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "homeAutomationDeviceMonitorMetadataError",
        "event": "home automation device monitor metadata error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of home automation device monitor metadata error",
        "classDescription": "class contained all basic information/functinality of a home automation device monitor metadata error"
    }
