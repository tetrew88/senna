"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostSerializationEvents.sennaHostSerializationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaHostSerializationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaHostSerializationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaHostSerializationEvent
    target = SennaHostTarget()
    mothers = (HostSerializationEvent, SennaHostEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "sennaHostSerializationEvent",
        "event": "senna host serialization event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of senna host serialization event",
        "classDescription": "class contained all basic information/functinality of a senna host serialization event"
    }
