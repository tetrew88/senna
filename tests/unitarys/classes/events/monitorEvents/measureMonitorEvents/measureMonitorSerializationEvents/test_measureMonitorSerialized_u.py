"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorSerializationEvents.measureMonitorSerialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_measureMonitorSerialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MeasureMonitorSerialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MeasureMonitorSerialized
    target = MeasureMonitorTarget()
    mothers = (MonitorSerialized, MeasureMonitorSerializationEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "measureMonitorSerializationEvent",
        "event": "measure monitor serialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of measure monitor serialized event",
        "classDescription": "class contained all basic information/functinality of a measure monitor serialized event"
    }