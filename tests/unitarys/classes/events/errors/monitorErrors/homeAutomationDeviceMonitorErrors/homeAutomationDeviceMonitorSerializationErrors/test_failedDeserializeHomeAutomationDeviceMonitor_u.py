"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.homeAutomationDeviceMonitorErrors.homeAutomationDeviceMonitorSerializationErrors.failedDeserializeHomeAutomationDeviceMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDeserializeHomeAutomationDeviceMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDeserializeHomeAutomationDeviceMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDeserializeHomeAutomationDeviceMonitor
    target = HomeAutomationDeviceMonitorTarget()
    mothers = (FailedDeserializeMonitor, HomeAutomationDeviceMonitorSerializationError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "homeAutomationDeviceMonitorSerializationError",
        "event": "failed deserialize home automation device monitor",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of failed deserialize home automation device monitor error",
        "classDescription": "class contained all basic information/functinality of a failed deserialize home automation device monitor error"
    }
