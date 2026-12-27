"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorSerializationEvents.monitorSerializationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_monitorSerializationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MonitorSerializationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MonitorSerializationEvent
    target = MonitorTarget()
    mothers = (ClassSerializationEvent, MonitorEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "monitorSerializationEvent",
        "event": "monitor serialization event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of monitor serialization event",
        "classDescription": "class contained all basic information/functinality of a monitor serialization event"
    }
