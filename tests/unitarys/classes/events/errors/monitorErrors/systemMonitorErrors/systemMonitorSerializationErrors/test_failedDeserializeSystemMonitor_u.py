"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorSerializationErrors.failedDeserializeSystemMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDeserializeSystemMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDeserializeSystemMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDeserializeSystemMonitor
    target = SystemMonitorTarget()
    mothers = (FailedDeserializeMonitor, SystemMonitorSerializationError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "systemMonitorSerializationError",
        "event": "failed deserialize system monitor",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of failed deserialize system monitor error",
        "classDescription": "class contained all basic information/functinality of a failed deserialize system monitor error"
    }
