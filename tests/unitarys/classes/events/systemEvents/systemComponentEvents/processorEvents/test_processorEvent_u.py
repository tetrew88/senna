"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_processorEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessorEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessorEvent
    target = ProcessorTarget()
    mothers = (SystemComponentEvent,)
    defaultValues = {
        "eventType": "processorEvent",
        "event": "processor event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of processor event",
        "classDescription": "class contained all basic information/functinality of all processor event of the core"
    }
