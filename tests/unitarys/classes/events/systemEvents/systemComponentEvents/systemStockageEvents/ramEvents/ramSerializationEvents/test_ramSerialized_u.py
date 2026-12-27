"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramSerializationEvents.ramSerialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_ramSerialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RamSerialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RamSerialized
    target = RamTarget()
    mothers = (SystemStockageSerialized, RamSerializationEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "ramSerializationEvent",
        "event": "ram serialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of ram serialized event",
        "classDescription": "class contained all basic information/functinality of a ram serialized event"
    }
