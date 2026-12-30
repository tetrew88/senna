"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.homeAutomationDeviceMonitorErrors.homeAutomationDeviceMonitorSerializationErrors.homeAutomationDeviceMonitorSerializationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceMonitorSerializationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceMonitorSerializationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceMonitorSerializationError
    target = HomeAutomationDeviceMonitorTarget()
    mothers = (MonitorSerializationError, HomeAutomationDeviceMonitorError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "homeAutomationDeviceMonitorSerializationError",
        "event": "home automation device monitor serialization error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of home automation device monitor serialization error",
        "classDescription": "class contained all basic information/functinality of a home automation device monitor serialization error"
    }
