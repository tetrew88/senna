"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemSerializationEvents.systemDeserialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemDeserialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemDeserialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemDeserialized
    target = SystemTarget()
    mothers = (SystemSerializationEvent,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "systemSerializationEvent",
        "event": "system deserialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system deserialized event",
        "classDescription": "class contained all basic information/functinality of a system deserialized event"
    }
