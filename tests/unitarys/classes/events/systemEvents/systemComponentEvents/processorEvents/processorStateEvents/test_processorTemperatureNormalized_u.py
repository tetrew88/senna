"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorStateEvents.processorTemperatureNormalized import *
from tests.commons.commonTargetEventTests_u import *

class Test_processorTemperatureNormalized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessorTemperatureNormalized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessorTemperatureNormalized
    target = ProcessorTarget()
    mothers = (ProcessorStateEvent,)
    defaultValues = {
        "stateName": "processorTemperature",
        "oldState": "",
        "newState": "",
        "eventType": "processorStateEvent",
        "event": "processor temperature normalized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of processor temperature normalized event",
        "classDescription": "class contained all basic information/functinality of a processor temperature normalized event"
    }
