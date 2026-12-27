"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processStateEvents.processStateChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_processStateChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessStateChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessStateChanged
    target = ProcessTarget()
    mothers = (ProcessStateEvent,)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "processStateEvent",
        "event": "process state changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of process state changed event",
        "classDescription": "class contained all basic information/functinality of a process state changed event"
    }
