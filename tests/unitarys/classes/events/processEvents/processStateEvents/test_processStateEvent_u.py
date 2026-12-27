"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processStateEvents.processStateEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_processStateEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessStateEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessStateEvent
    target = ProcessTarget()
    mothers = (ClassStateEvent, ProcessEvent)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "processStateEvent",
        "event": "process state event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of process state event",
        "classDescription": "class contained all basic information/functinality of a process state event"
    }
