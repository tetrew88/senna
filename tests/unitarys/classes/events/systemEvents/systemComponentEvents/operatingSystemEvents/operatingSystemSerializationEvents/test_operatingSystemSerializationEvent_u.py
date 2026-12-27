"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemSerializationEvents.operatingSystemSerializationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_operatingSystemSerializationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the OperatingSystemSerializationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = OperatingSystemSerializationEvent
    target = OperatingSystemTarget()
    mothers = (SystemComponentSerializationEvent, OperatingSystemEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "operatingSystemSerializationEvent",
        "event": "operating system serialization event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of operating system serialization event",
        "classDescription": "class contained all basic information/functinality of an operating system serialization event"
    }
