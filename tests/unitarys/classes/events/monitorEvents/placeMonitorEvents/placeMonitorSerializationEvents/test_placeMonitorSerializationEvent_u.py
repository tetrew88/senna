"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorSerializationEvents.placeMonitorSerializationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeMonitorSerializationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceMonitorSerializationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceMonitorSerializationEvent
    target = PlaceMonitorTarget()
    mothers = (MonitorSerializationEvent, PlaceMonitorEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "placeMonitorSerializationEvent",
        "event": "place monitor serialization event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of place monitor serialization event",
        "classDescription": "class contained all basic information/functinality of a place monitor serialization event"
    }