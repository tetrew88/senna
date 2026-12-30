"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.homeAutomationDeviceMonitorErrors.homeAutomationDeviceMonitorLifeCycleErrors.homeAutomationDeviceMonitorLifeCycleError import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceMonitorLifeCycleError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceMonitorLifeCycleError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceMonitorLifeCycleError
    target = HomeAutomationDeviceMonitorTarget()
    mothers = (MonitorLifeCycleError, HomeAutomationDeviceMonitorError)
    defaultValues = {
        "eventType": "homeAutomationDeviceMonitorLifeCycleError",
        "event": "home automation device monitor life cycle error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of home automation device monitor life cycle error",
        "classDescription": "class contained all basic information/functinality of a home automation device monitor life cycle error"
    }
