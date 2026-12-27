"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentSerializationEvents.systemComponentDeserialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemComponentDeserialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemComponentDeserialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemComponentDeserialized
    target = SystemComponentTarget()
    mothers = (SystemComponentSerializationEvent,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "systemComponentSerializationEvent",
        "event": "system component deserialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system component deserialized event",
        "classDescription": "class contained all basic information/functinality of a system component deserialized event"
    }
