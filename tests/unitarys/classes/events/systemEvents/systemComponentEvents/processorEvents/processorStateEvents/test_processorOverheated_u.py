"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorStateEvents.processorOverheated import *
from tests.commons.commonTargetEventTests_u import *

class Test_processorOverheated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessorOverheated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessorOverheated
    target = ProcessorTarget()
    mothers = (ProcessorStateEvent,)
    defaultValues = {
        "stateName": "processorTemperature",
        "oldState": "",
        "newState": "",
        "eventType": "processorStateEvent",
        "event": "processor overheated",
        "eventCode": 0,
        "eventLevel": 2,
        "description": "instance of processor overheated event",
        "classDescription": "class contained all basic information/functinality of a processor overheated event"
    }
