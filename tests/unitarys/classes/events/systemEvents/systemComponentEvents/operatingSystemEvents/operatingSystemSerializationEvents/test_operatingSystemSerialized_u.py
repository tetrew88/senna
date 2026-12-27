"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemSerializationEvents.operatingSystemSerialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_operatingSystemSerialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the OperatingSystemSerialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = OperatingSystemSerialized
    target = OperatingSystemTarget()
    mothers = (SystemComponentSerialized, OperatingSystemSerializationEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "operatingSystemSerializationEvent",
        "event": "operating system serialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of operating system serialized event",
        "classDescription": "class contained all basic information/functinality of an operating system serialized event"
    }
