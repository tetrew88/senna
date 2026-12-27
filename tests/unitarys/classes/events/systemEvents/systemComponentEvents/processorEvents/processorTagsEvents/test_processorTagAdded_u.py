"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorTagsEvents.processorTagAdded import *
from tests.commons.commonTargetEventTests_u import *

class Test_processorTagAdded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessorTagAdded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessorTagAdded
    target = ProcessorTarget()
    mothers = (SystemComponentTagAdded, ProcessorTagsEvent)
    defaultValues = {
        "targetTag": "",
        "tagAction": "added",
        "eventType": "processorTagsEvent",
        "event": "processor tag added",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of processor tag added event",
        "classDescription": "class contained all basic information/functinality of a processor tag added event"
    }
