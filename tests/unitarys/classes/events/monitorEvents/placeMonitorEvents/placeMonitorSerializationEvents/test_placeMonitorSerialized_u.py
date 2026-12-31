"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorSerializationEvents.placeMonitorSerialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeMonitorSerialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceMonitorSerialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceMonitorSerialized
    target = PlaceMonitorTarget()
    mothers = (MonitorSerialized, PlaceMonitorSerializationEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "placeMonitorSerializationEvent",
        "event": "place monitor serialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of place monitor serialized event",
        "classDescription": "class contained all basic information/functinality of a place monitor serialized event"
    }