"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorSerializationErrors.failedDeserializeModMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDeserializeModMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDeserializeModMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDeserializeModMonitor
    target = ModMonitorTarget()
    mothers = (FailedDeserializeMonitor, ModMonitorSerializationError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "modMonitorSerializationError",
        "event": "failed deserialize mod monitor",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of failed deserialize mod monitor error",
        "classDescription": "class contained all basic information/functinality of a failed deserialize mod monitor error"
    }
