"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorSerializationEvents.processorSerialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_processorSerialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessorSerialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessorSerialized
    target = ProcessorTarget()
    mothers = (SystemComponentSerialized, ProcessorSerializationEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "processorSerializationEvent",
        "event": "processor serialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of processor serialized event",
        "classDescription": "class contained all basic information/functinality of a processor serialized event"
    }
