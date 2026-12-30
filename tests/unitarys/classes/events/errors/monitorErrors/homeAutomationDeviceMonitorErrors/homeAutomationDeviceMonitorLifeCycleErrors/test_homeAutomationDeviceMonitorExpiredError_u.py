"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.homeAutomationDeviceMonitorErrors.homeAutomationDeviceMonitorLifeCycleErrors.homeAutomationDeviceMonitorExpiredError import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceMonitorExpiredError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceMonitorExpiredError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceMonitorExpiredError
    target = HomeAutomationDeviceMonitorTarget()
    mothers = (MonitorExpiredError, HomeAutomationDeviceMonitorLifeCycleError)
    defaultValues = {
        "eventType": "homeAutomationDeviceMonitorLifeCycleError",
        "event": "home automation device monitor expired error",
        "eventCode": 410,
        "eventLevel": 2,
        "description": "instance of home automation device monitor expired error",
        "classDescription": "class contained all basic information/functinality of a home automation device monitor expired error"
    }
