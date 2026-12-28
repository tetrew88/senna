"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessSerializationEvents.externalProcessDeserialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalProcessDeserialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalProcessDeserialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalProcessDeserialized
    target = ExternalProcessTarget()
    mothers = (ProcessDeserialized, ExternalProcessSerializationEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "externalProcessSerializationEvent",
        "event": "external process deserialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of external process deserialized event",
        "classDescription": "class contained all basic information/functinality of an external process deserialized event"
    }
