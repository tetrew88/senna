"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorMetadataEvents.processorMetadataEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_processorMetadataEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessorMetadataEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessorMetadataEvent
    target = ProcessorTarget()
    mothers = (SystemComponentMetadataEvent, ProcessorEvent)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "processorMetadataEvent",
        "event": "processor metadata event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of processor metadata event",
        "classDescription": "class contained all basic information/functinality of a processor metadata event"
    }
