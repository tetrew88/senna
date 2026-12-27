"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processStateEvents.processLocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_processLocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessLocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessLocked
    target = ProcessTarget()
    mothers = (ProcessStateChanged,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "processStateEvent",
        "event": "process locked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of process locked event",
        "classDescription": "class contained all basic information/functinality of a process locked event"
    }
