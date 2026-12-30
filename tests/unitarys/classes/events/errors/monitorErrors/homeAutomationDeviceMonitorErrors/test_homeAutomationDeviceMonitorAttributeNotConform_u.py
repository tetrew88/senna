"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.homeAutomationDeviceMonitorErrors.homeAutomationDeviceMonitorAttributeNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceMonitorAttributeNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceMonitorAttributeNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceMonitorAttributeNotConform
    target = HomeAutomationDeviceMonitorTarget()
    mothers = (MonitorAttributeNotConform, HomeAutomationDeviceMonitorError)
    defaultValues = {
        "attributeName": "",
        "expectedType": "",
        "eventType": "homeAutomationDeviceMonitorError",
        "event": "home automation device monitor attribute not conform",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of home automation device monitor attribute not conform error",
        "classDescription": "class contained all basic information/functinality of a home automation device monitor attribute not conform error"
    }
