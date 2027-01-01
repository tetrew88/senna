"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorSerializationErrors.failedDeserializeMeasureMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDeserializeMeasureMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDeserializeMeasureMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDeserializeMeasureMonitor
    target = MeasureMonitorTarget()
    mothers = (FailedDeserializeMonitor, MeasureMonitorSerializationError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "measureMonitorSerializationError",
        "event": "failed deserialize measure monitor",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of failed deserialize measure monitor error",
        "classDescription": "class contained all basic information/functinality of a failed deserialize measure monitor error"
    }