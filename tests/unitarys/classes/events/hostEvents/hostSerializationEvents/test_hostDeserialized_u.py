"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostSerializationEvents.hostDeserialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostDeserialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostDeserialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostDeserialized
    target = HostTarget()
    mothers = (HostSerializationEvent,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "hostSerializationEvent",
        "event": "host deserialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of host deserialized event",
        "classDescription": "class contained all basic information/functinality of a host deserialized event"
    }
