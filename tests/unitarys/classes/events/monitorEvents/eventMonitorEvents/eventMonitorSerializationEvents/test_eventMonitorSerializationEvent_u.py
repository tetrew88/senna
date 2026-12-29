"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorSerializationEvents.eventMonitorSerializationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventMonitorSerializationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventMonitorSerializationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventMonitorSerializationEvent
    target = EventMonitorTarget()
    mothers = (MonitorSerializationEvent, EventMonitorEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "eventMonitorSerializationEvent",
        "event": "event monitor serialization event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of event monitor serialization event",
        "classDescription": "class contained all basic information/functinality of an event monitor serialization event"
    }
