"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostSerializationEvents.externalHostDeserialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalHostDeserialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalHostDeserialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalHostDeserialized
    target = ExternalHostTarget()
    mothers = (HostDeserialized, ExternalHostSerializationEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "externalHostSerializationEvent",
        "event": "external host deserialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of external host deserialized event",
        "classDescription": "class contained all basic information/functinality of an external host deserialized event"
    }
