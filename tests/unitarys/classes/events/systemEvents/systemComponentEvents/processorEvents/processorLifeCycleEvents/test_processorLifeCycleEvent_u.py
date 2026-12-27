"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorLifeCycleEvents.processorLifeCycleEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_processorLifeCycleEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessorLifeCycleEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessorLifeCycleEvent
    target = ProcessorTarget()
    mothers = (SystemComponentLifeCycleEvent, ProcessorEvent)
    defaultValues = {
        "eventType": "processorLifeCycleEvent",
        "event": "processor life cycle event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of processor life cycle event",
        "classDescription": "class contained all basic information/functinality of a processor life cycle event"
    }
