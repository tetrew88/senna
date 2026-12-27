"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemSerializationEvents.systemSerialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemSerialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemSerialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemSerialized
    target = SystemTarget()
    mothers = (SystemSerializationEvent,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "systemSerializationEvent",
        "event": "system serialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system serialized event",
        "classDescription": "class contained all basic information/functinality of a system serialized event"
    }
