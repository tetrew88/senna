"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorStateEvents.processorActivated import *
from tests.commons.commonTargetEventTests_u import *

class Test_processorActivated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessorActivated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessorActivated
    target = ProcessorTarget()
    mothers = (SystemComponentActivated, ProcessorStateChanged)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "processorStateEvent",
        "event": "processor activated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of processor activated event",
        "classDescription": "class contained all basic information/functinality of a processor activated event"
    }
