"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorStateEvents.processorLoadNormalized import *
from tests.commons.commonTargetEventTests_u import *

class Test_processorLoadNormalized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessorLoadNormalized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessorLoadNormalized
    target = ProcessorTarget()
    mothers = (ProcessorStateEvent,)
    defaultValues = {
        "stateName": "processorUsagePercentage",
        "oldState": "",
        "newState": "",
        "eventType": "processorStateEvent",
        "event": "processor load normalized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of processor load normalized event",
        "classDescription": "class contained all basic information/functinality of a processor load normalized event"
    }
