"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modSerializationEvents.modSerializationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_modSerializationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModSerializationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModSerializationEvent
    target = ModTarget()
    mothers = (ClassSerializationEvent, ModEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "modSerializationEvent",
        "event": "mod serialization event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of mod serialization event",
        "classDescription": "class contained all basic information/functinality of a mod serialization event"
    }
