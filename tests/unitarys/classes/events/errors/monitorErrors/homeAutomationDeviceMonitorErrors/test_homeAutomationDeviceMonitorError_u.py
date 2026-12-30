"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.homeAutomationDeviceMonitorErrors.homeAutomationDeviceMonitorError import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceMonitorError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceMonitorError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceMonitorError
    target = HomeAutomationDeviceMonitorTarget()
    mothers = (HomeAutomationDeviceMonitorEvent, MonitorError)
    defaultValues = {
        "eventType": "homeAutomationDeviceMonitorError",
        "event": "home automation device monitor error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device monitor error",
        "classDescription": "class contained all basic information/functinality of all home automation device monitor error of the core"
    }
