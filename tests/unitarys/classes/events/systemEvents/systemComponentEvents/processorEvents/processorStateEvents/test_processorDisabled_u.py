"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorStateEvents.processorDisabled import *
from tests.commons.commonTargetEventTests_u import *

class Test_processorDisabled_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessorDisabled

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessorDisabled
    target = ProcessorTarget()
    mothers = (SystemComponentDisabled, ProcessorStateChanged)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "processorStateEvent",
        "event": "processor disabled",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of processor disabled event",
        "classDescription": "class contained all basic information/functinality of a processor disabled event"
    }
