"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorSerializationEvents.eventMonitorSerialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventMonitorSerialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventMonitorSerialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventMonitorSerialized
    target = EventMonitorTarget()
    mothers = (MonitorSerialized, EventMonitorSerializationEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "eventMonitorSerializationEvent",
        "event": "event monitor serialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of event monitor serialized event",
        "classDescription": "class contained all basic information/functinality of an event monitor serialized event"
    }
