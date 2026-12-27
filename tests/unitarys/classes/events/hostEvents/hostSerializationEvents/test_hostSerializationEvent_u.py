"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostSerializationEvents.hostSerializationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostSerializationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostSerializationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostSerializationEvent
    target = HostTarget()
    mothers = (ClassSerializationEvent, HostEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "hostSerializationEvent",
        "event": "host serialization event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of host serialization event",
        "classDescription": "class contained all basic information/functinality of a host serialization event"
    }
