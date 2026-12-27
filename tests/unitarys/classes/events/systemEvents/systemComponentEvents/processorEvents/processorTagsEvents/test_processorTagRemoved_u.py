"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorTagsEvents.processorTagRemoved import *
from tests.commons.commonTargetEventTests_u import *

class Test_processorTagRemoved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessorTagRemoved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessorTagRemoved
    target = ProcessorTarget()
    mothers = (SystemComponentTagRemoved, ProcessorTagsEvent)
    defaultValues = {
        "targetTag": "",
        "tagAction": "removed",
        "eventType": "processorTagsEvent",
        "event": "processor tag removed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of processor tag removed event",
        "classDescription": "class contained all basic information/functinality of a processor tag removed event"
    }
