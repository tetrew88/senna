"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorStateEvents.processorStateChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_processorStateChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessorStateChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessorStateChanged
    target = ProcessorTarget()
    mothers = (SystemComponentStateChanged, ProcessorStateEvent)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "processorStateEvent",
        "event": "processor state changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of processor state changed event",
        "classDescription": "class contained all basic information/functinality of a processor state changed event"
    }
