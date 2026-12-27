"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processSerializationEvents.processSerialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_processSerialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessSerialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessSerialized
    target = ProcessTarget()
    mothers = (ProcessSerializationEvent,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "processSerializationEvent",
        "event": "process serialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of process serialized event",
        "classDescription": "class contained all basic information/functinality of a process serialized event"
    }
