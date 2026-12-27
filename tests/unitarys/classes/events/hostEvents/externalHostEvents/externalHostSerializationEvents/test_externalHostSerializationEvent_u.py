"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostSerializationEvents.externalHostSerializationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalHostSerializationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalHostSerializationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalHostSerializationEvent
    target = ExternalHostTarget()
    mothers = (HostSerializationEvent, ExternalHostEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "externalHostSerializationEvent",
        "event": "external host serialization event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of external host serialization event",
        "classDescription": "class contained all basic information/functinality of an external host serialization event"
    }
