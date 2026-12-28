"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessSerializationEvents.sennaProcessSerialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaProcessSerialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaProcessSerialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaProcessSerialized
    target = SennaProcessTarget()
    mothers = (ProcessSerialized, SennaProcessSerializationEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "sennaProcessSerializationEvent",
        "event": "senna process serialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of senna process serialized event",
        "classDescription": "class contained all basic information/functinality of a senna process serialized event"
    }
