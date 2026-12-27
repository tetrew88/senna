"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorStateEvents.processorOverloaded import *
from tests.commons.commonTargetEventTests_u import *

class Test_processorOverloaded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessorOverloaded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessorOverloaded
    target = ProcessorTarget()
    mothers = (ProcessorStateEvent,)
    defaultValues = {
        "stateName": "processorUsagePercentage",
        "oldState": "",
        "newState": "",
        "eventType": "processorStateEvent",
        "event": "processor overloaded",
        "eventCode": 0,
        "eventLevel": 2,
        "description": "instance of processor overloaded event",
        "classDescription": "class contained all basic information/functinality of a processor overloaded event"
    }
