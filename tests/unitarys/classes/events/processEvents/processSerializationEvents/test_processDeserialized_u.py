"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processSerializationEvents.processDeserialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_processDeserialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessDeserialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessDeserialized
    target = ProcessTarget()
    mothers = (ProcessSerializationEvent,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "processSerializationEvent",
        "event": "process deserialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of process deserialized event",
        "classDescription": "class contained all basic information/functinality of a process deserialized event"
    }
