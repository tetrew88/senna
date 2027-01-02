"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeSerializationEvents.childModeSerializationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_childModeSerializationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ChildModeSerializationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ChildModeSerializationEvent
    target = ChildModeTarget()
    mothers = (ClassSerializationEvent, ChildModeEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "childModeSerializationEvent",
        "event": "child mode serialization event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of child mode serialization event",
        "classDescription": "class contained all basic information/functinality of a child mode serialization event"
    }
