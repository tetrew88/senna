"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorSerializationErrors.failedSerializeMeasureMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSerializeMeasureMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSerializeMeasureMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSerializeMeasureMonitor
    target = MeasureMonitorTarget()
    mothers = (FailedSerializeMonitor, MeasureMonitorSerializationError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "measureMonitorSerializationError",
        "event": "failed serialize measure monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed serialize measure monitor error",
        "classDescription": "class contained all basic information/functinality of a failed serialize measure monitor error"
    }