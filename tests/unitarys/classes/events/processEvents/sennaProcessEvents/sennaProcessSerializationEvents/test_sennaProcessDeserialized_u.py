"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessSerializationEvents.sennaProcessDeserialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaProcessDeserialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaProcessDeserialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaProcessDeserialized
    target = SennaProcessTarget()
    mothers = (ProcessDeserialized, SennaProcessSerializationEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "sennaProcessSerializationEvent",
        "event": "senna process deserialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of senna process deserialized event",
        "classDescription": "class contained all basic information/functinality of a senna process deserialized event"
    }
