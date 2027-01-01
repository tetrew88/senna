"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorSerializationErrors.measureMonitorSerializationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_measureMonitorSerializationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MeasureMonitorSerializationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MeasureMonitorSerializationError
    target = MeasureMonitorTarget()
    mothers = (MonitorSerializationError, MeasureMonitorError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "measureMonitorSerializationError",
        "event": "measure monitor serialization error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of measure monitor serialization error",
        "classDescription": "class contained all basic information/functinality of a measure monitor serialization error"
    }