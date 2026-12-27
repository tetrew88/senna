"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostSerializationEvents.externalHostSerialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalHostSerialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalHostSerialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalHostSerialized
    target = ExternalHostTarget()
    mothers = (HostSerialized, ExternalHostSerializationEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "externalHostSerializationEvent",
        "event": "external host serialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of external host serialized event",
        "classDescription": "class contained all basic information/functinality of an external host serialized event"
    }
