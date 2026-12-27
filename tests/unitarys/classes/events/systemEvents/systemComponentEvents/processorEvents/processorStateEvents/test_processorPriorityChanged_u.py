"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorStateEvents.processorPriorityChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_processorPriorityChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessorPriorityChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessorPriorityChanged
    target = ProcessorTarget()
    mothers = (SystemComponentPriorityChanged, ProcessorStateChanged)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "processorStateEvent",
        "event": "processor priority changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of processor priority changed event",
        "classDescription": "class contained all basic information/functinality of a processor priority changed event"
    }
