"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.homeAutomationDeviceMonitorErrors.homeAutomationDeviceMonitorSerializationErrors.failedSerializeHomeAutomationDeviceMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSerializeHomeAutomationDeviceMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSerializeHomeAutomationDeviceMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSerializeHomeAutomationDeviceMonitor
    target = HomeAutomationDeviceMonitorTarget()
    mothers = (FailedSerializeMonitor, HomeAutomationDeviceMonitorSerializationError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "homeAutomationDeviceMonitorSerializationError",
        "event": "failed serialize home automation device monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed serialize home automation device monitor error",
        "classDescription": "class contained all basic information/functinality of a failed serialize home automation device monitor error"
    }
