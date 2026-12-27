"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorTagsEvents.processorTagsUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_processorTagsUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessorTagsUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessorTagsUpdated
    target = ProcessorTarget()
    mothers = (SystemComponentTagsUpdated, ProcessorTagsEvent)
    defaultValues = {
        "targetTag": "",
        "tagAction": "updated",
        "eventType": "processorTagsEvent",
        "event": "processor tags updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of processor tags updated event",
        "classDescription": "class contained all basic information/functinality of a processor tags updated event"
    }
