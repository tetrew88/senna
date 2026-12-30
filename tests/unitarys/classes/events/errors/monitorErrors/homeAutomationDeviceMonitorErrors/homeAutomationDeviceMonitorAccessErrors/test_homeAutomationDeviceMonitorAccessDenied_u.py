"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.homeAutomationDeviceMonitorErrors.homeAutomationDeviceMonitorAccessErrors.homeAutomationDeviceMonitorAccessDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceMonitorAccessDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceMonitorAccessDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceMonitorAccessDenied
    target = HomeAutomationDeviceMonitorTarget()
    mothers = (MonitorAccessDenied, HomeAutomationDeviceMonitorAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "homeAutomationDeviceMonitorAccessError",
        "event": "home automation device monitor access denied",
        "eventCode": 403,
        "eventLevel": 3,
        "description": "instance of home automation device monitor access denied error",
        "classDescription": "class contained all basic information/functinality of a home automation device monitor access denied error"
    }
