"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.homeAutomationDeviceMonitorErrors.homeAutomationDeviceMonitorTagsErrors.homeAutomationDeviceMonitorTagsError import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceMonitorTagsError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceMonitorTagsError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceMonitorTagsError
    target = HomeAutomationDeviceMonitorTarget()
    mothers = (MonitorTagsError, HomeAutomationDeviceMonitorError)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "homeAutomationDeviceMonitorTagsError",
        "event": "home automation device monitor tags error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of home automation device monitor tags error",
        "classDescription": "class contained all basic information/functinality of a home automation device monitor tags error"
    }
