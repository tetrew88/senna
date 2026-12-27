"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorStateEvents.processorUnlocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_processorUnlocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessorUnlocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessorUnlocked
    target = ProcessorTarget()
    mothers = (SystemComponentUnlocked, ProcessorStateChanged)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "processorStateEvent",
        "event": "processor unlocked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of processor unlocked event",
        "classDescription": "class contained all basic information/functinality of a processor unlocked event"
    }
