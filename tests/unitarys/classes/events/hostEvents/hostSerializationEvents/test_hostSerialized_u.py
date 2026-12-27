"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostSerializationEvents.hostSerialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostSerialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostSerialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostSerialized
    target = HostTarget()
    mothers = (HostSerializationEvent,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "hostSerializationEvent",
        "event": "host serialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of host serialized event",
        "classDescription": "class contained all basic information/functinality of a host serialized event"
    }
