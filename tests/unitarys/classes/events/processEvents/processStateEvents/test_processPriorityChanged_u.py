"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processStateEvents.processPriorityChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_processPriorityChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessPriorityChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessPriorityChanged
    target = ProcessTarget()
    mothers = (ProcessStateChanged,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "processStateEvent",
        "event": "process priority changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of process priority changed event",
        "classDescription": "class contained all basic information/functinality of a process priority changed event"
    }
