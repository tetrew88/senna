"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorStateEvents.processorLocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_processorLocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessorLocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessorLocked
    target = ProcessorTarget()
    mothers = (SystemComponentLocked, ProcessorStateChanged)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "processorStateEvent",
        "event": "processor locked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of processor locked event",
        "classDescription": "class contained all basic information/functinality of a processor locked event"
    }
