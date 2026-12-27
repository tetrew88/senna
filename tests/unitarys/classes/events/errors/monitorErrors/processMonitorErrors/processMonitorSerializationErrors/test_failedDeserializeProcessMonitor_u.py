"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorSerializationErrors.failedDeserializeProcessMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDeserializeProcessMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDeserializeProcessMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDeserializeProcessMonitor
    target = ProcessMonitorTarget()
    mothers = (FailedDeserializeMonitor, ProcessMonitorSerializationError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "processMonitorSerializationError",
        "event": "failed deserialize process monitor",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of failed deserialize process monitor error",
        "classDescription": "class contained all basic information/functinality of a failed deserialize process monitor error"
    }
