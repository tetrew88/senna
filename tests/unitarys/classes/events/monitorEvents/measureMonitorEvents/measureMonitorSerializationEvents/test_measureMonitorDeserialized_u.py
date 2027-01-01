"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorSerializationEvents.measureMonitorDeserialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_measureMonitorDeserialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MeasureMonitorDeserialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MeasureMonitorDeserialized
    target = MeasureMonitorTarget()
    mothers = (MonitorDeserialized, MeasureMonitorSerializationEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "measureMonitorSerializationEvent",
        "event": "measure monitor deserialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of measure monitor deserialized event",
        "classDescription": "class contained all basic information/functinality of a measure monitor deserialized event"
    }