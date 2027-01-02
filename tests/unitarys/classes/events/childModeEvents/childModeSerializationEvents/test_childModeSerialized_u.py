"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeSerializationEvents.childModeSerialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_childModeSerialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ChildModeSerialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ChildModeSerialized
    target = ChildModeTarget()
    mothers = (ChildModeSerializationEvent,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "childModeSerializationEvent",
        "event": "child mode serialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of child mode serialized event",
        "classDescription": "class contained all basic information/functinality of a child mode serialized event"
    }
