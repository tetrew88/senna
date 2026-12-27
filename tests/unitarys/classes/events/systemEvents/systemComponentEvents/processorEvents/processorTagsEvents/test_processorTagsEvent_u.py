"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorTagsEvents.processorTagsEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_processorTagsEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessorTagsEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessorTagsEvent
    target = ProcessorTarget()
    mothers = (SystemComponentTagsEvent, ProcessorEvent)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "processorTagsEvent",
        "event": "processor tags event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of processor tags event",
        "classDescription": "class contained all basic information/functinality of a processor tags event"
    }
