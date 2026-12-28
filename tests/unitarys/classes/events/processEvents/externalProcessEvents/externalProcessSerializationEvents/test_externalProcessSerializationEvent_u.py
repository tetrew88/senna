"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessSerializationEvents.externalProcessSerializationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalProcessSerializationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalProcessSerializationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalProcessSerializationEvent
    target = ExternalProcessTarget()
    mothers = (ProcessSerializationEvent, ExternalProcessEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "externalProcessSerializationEvent",
        "event": "external process serialization event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of external process serialization event",
        "classDescription": "class contained all basic information/functinality of an external process serialization event"
    }
