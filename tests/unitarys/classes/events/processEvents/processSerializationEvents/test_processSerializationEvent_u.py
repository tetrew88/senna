"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processSerializationEvents.processSerializationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_processSerializationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessSerializationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessSerializationEvent
    target = ProcessTarget()
    mothers = (ClassSerializationEvent, ProcessEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "processSerializationEvent",
        "event": "process serialization event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of process serialization event",
        "classDescription": "class contained all basic information/functinality of a process serialization event"
    }
