"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorLifeCycleEvents.processorInitialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_processorInitialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessorInitialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessorInitialized
    target = ProcessorTarget()
    mothers = (SystemComponentInitialized, ProcessorLifeCycleEvent)
    defaultValues = {
        "eventType": "processorLifeCycleEvent",
        "event": "processor initialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of processor initialized event",
        "classDescription": "class contained all basic information/functinality of a processor initialized event"
    }
