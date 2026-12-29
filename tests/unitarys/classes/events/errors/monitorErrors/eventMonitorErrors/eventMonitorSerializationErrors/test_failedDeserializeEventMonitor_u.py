"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorSerializationErrors.failedDeserializeEventMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDeserializeEventMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDeserializeEventMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDeserializeEventMonitor
    target = EventMonitorTarget()
    mothers = (FailedDeserializeMonitor, EventMonitorSerializationError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "eventMonitorSerializationError",
        "event": "failed deserialize event monitor",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of failed deserialize event monitor error",
        "classDescription": "class contained all basic information/functinality of a failed deserialize event monitor error"
    }
