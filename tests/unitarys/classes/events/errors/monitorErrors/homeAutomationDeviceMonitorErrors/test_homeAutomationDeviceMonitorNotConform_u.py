"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.homeAutomationDeviceMonitorErrors.homeAutomationDeviceMonitorNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceMonitorNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceMonitorNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceMonitorNotConform
    target = HomeAutomationDeviceMonitorTarget()
    mothers = (MonitorNotConform, HomeAutomationDeviceMonitorError)
    defaultValues = {
        "eventType": "homeAutomationDeviceMonitorError",
        "event": "home automation device monitor not conform",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of home automation device monitor not conform error",
        "classDescription": "class contained all basic information/functinality of a home automation device monitor not conform error"
    }
