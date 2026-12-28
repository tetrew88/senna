"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessSerializationEvents.sennaProcessSerializationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaProcessSerializationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaProcessSerializationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaProcessSerializationEvent
    target = SennaProcessTarget()
    mothers = (ProcessSerializationEvent, SennaProcessEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "sennaProcessSerializationEvent",
        "event": "senna process serialization event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of senna process serialization event",
        "classDescription": "class contained all basic information/functinality of a senna process serialization event"
    }
