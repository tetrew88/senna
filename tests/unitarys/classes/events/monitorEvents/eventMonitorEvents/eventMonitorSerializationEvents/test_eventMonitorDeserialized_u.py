"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorSerializationEvents.eventMonitorDeserialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventMonitorDeserialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventMonitorDeserialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventMonitorDeserialized
    target = EventMonitorTarget()
    mothers = (MonitorDeserialized, EventMonitorSerializationEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "eventMonitorSerializationEvent",
        "event": "event monitor deserialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of event monitor deserialized event",
        "classDescription": "class contained all basic information/functinality of an event monitor deserialized event"
    }
