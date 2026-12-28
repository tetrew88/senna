"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessSerializationEvents.externalProcessSerialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalProcessSerialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalProcessSerialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalProcessSerialized
    target = ExternalProcessTarget()
    mothers = (ProcessSerialized, ExternalProcessSerializationEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "externalProcessSerializationEvent",
        "event": "external process serialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of external process serialized event",
        "classDescription": "class contained all basic information/functinality of an external process serialized event"
    }
