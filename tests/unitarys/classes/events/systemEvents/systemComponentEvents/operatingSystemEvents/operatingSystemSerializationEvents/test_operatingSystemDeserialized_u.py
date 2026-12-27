"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemSerializationEvents.operatingSystemDeserialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_operatingSystemDeserialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the OperatingSystemDeserialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = OperatingSystemDeserialized
    target = OperatingSystemTarget()
    mothers = (SystemComponentDeserialized, OperatingSystemSerializationEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "operatingSystemSerializationEvent",
        "event": "operating system deserialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of operating system deserialized event",
        "classDescription": "class contained all basic information/functinality of an operating system deserialized event"
    }
