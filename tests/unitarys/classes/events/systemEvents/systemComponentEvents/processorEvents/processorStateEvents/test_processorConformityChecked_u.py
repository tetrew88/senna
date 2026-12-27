"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorStateEvents.processorConformityChecked import *
from tests.commons.commonTargetEventTests_u import *

class Test_processorConformityChecked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessorConformityChecked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessorConformityChecked
    target = ProcessorTarget()
    mothers = (SystemComponentConformityChecked, ProcessorStateChanged)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "processorStateEvent",
        "event": "processor conformity checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of processor conformity checked event",
        "classDescription": "class contained all basic information/functinality of a processor conformity checked event"
    }
