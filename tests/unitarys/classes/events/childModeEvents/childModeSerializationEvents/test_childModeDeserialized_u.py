"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeSerializationEvents.childModeDeserialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_childModeDeserialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ChildModeDeserialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ChildModeDeserialized
    target = ChildModeTarget()
    mothers = (ChildModeSerializationEvent,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "childModeSerializationEvent",
        "event": "child mode deserialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of child mode deserialized event",
        "classDescription": "class contained all basic information/functinality of a child mode deserialized event"
    }
