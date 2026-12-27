"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostSerializationEvents.sennaHostDeserialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaHostDeserialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaHostDeserialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaHostDeserialized
    target = SennaHostTarget()
    mothers = (HostDeserialized, SennaHostSerializationEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "sennaHostSerializationEvent",
        "event": "senna host deserialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of senna host deserialized event",
        "classDescription": "class contained all basic information/functinality of a senna host deserialized event"
    }
