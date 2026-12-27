"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorStateEvents.processorStateEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_processorStateEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessorStateEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessorStateEvent
    target = ProcessorTarget()
    mothers = (SystemComponentStateEvent, ProcessorEvent)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "processorStateEvent",
        "event": "processor state event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of processor state event",
        "classDescription": "class contained all basic information/functinality of a processor state event"
    }
