"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorSerializationEvents.processorDeserialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_processorDeserialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessorDeserialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessorDeserialized
    target = ProcessorTarget()
    mothers = (SystemComponentDeserialized, ProcessorSerializationEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "processorSerializationEvent",
        "event": "processor deserialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of processor deserialized event",
        "classDescription": "class contained all basic information/functinality of a processor deserialized event"
    }
