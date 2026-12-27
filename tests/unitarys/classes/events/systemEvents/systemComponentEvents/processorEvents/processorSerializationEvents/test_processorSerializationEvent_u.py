"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorSerializationEvents.processorSerializationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_processorSerializationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessorSerializationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessorSerializationEvent
    target = ProcessorTarget()
    mothers = (SystemComponentSerializationEvent, ProcessorEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "processorSerializationEvent",
        "event": "processor serialization event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of processor serialization event",
        "classDescription": "class contained all basic information/functinality of a processor serialization event"
    }
