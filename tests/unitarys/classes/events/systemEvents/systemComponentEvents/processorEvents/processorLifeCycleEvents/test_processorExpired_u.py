"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorLifeCycleEvents.processorExpired import *
from tests.commons.commonTargetEventTests_u import *

class Test_processorExpired_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessorExpired

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessorExpired
    target = ProcessorTarget()
    mothers = (SystemComponentExpired, ProcessorLifeCycleEvent)
    defaultValues = {
        "eventType": "processorLifeCycleEvent",
        "event": "processor expired",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of processor expired event",
        "classDescription": "class contained all basic information/functinality of a processor expired event"
    }
