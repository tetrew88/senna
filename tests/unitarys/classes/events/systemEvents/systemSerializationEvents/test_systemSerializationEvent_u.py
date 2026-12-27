"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemSerializationEvents.systemSerializationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemSerializationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemSerializationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemSerializationEvent
    target = SystemTarget()
    mothers = (ClassSerializationEvent, SystemEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "systemSerializationEvent",
        "event": "system serialization event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system serialization event",
        "classDescription": "class contained all basic information/functinality of a system serialization event"
    }
