"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.homeAutomationDeviceMonitorErrors.homeAutomationDeviceMonitorAccessErrors.homeAutomationDeviceMonitorAccessError import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceMonitorAccessError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceMonitorAccessError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceMonitorAccessError
    target = HomeAutomationDeviceMonitorTarget()
    mothers = (MonitorAccessError, HomeAutomationDeviceMonitorError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "homeAutomationDeviceMonitorAccessError",
        "event": "home automation device monitor access error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of home automation device monitor access error",
        "classDescription": "class contained all basic information/functinality of a home automation device monitor access error"
    }
