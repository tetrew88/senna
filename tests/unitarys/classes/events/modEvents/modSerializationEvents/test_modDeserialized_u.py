"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modSerializationEvents.modDeserialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_modDeserialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModDeserialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModDeserialized
    target = ModTarget()
    mothers = (ModSerializationEvent,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "modSerializationEvent",
        "event": "mod deserialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of mod deserialized event",
        "classDescription": "class contained all basic information/functinality of a mod deserialized event"
    }
