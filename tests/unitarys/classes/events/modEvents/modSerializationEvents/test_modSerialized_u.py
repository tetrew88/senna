"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modSerializationEvents.modSerialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_modSerialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModSerialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModSerialized
    target = ModTarget()
    mothers = (ModSerializationEvent,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "modSerializationEvent",
        "event": "mod serialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of mod serialized event",
        "classDescription": "class contained all basic information/functinality of a mod serialized event"
    }
