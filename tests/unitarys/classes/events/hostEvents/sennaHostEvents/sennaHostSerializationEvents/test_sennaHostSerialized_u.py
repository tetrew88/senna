"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostSerializationEvents.sennaHostSerialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaHostSerialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaHostSerialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaHostSerialized
    target = SennaHostTarget()
    mothers = (HostSerialized, SennaHostSerializationEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "sennaHostSerializationEvent",
        "event": "senna host serialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of senna host serialized event",
        "classDescription": "class contained all basic information/functinality of a senna host serialized event"
    }
