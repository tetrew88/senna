"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorSerializationEvents.placeMonitorDeserialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeMonitorDeserialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceMonitorDeserialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceMonitorDeserialized
    target = PlaceMonitorTarget()
    mothers = (MonitorDeserialized, PlaceMonitorSerializationEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "placeMonitorSerializationEvent",
        "event": "place monitor deserialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of place monitor deserialized event",
        "classDescription": "class contained all basic information/functinality of a place monitor deserialized event"
    }