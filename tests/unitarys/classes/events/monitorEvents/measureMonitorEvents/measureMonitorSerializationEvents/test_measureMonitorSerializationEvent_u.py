"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorSerializationEvents.measureMonitorSerializationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_measureMonitorSerializationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MeasureMonitorSerializationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MeasureMonitorSerializationEvent
    target = MeasureMonitorTarget()
    mothers = (MonitorSerializationEvent, MeasureMonitorEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "measureMonitorSerializationEvent",
        "event": "measure monitor serialization event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of measure monitor serialization event",
        "classDescription": "class contained all basic information/functinality of a measure monitor serialization event"
    }