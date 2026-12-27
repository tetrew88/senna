"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processStateEvents.processUnlocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_processUnlocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessUnlocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessUnlocked
    target = ProcessTarget()
    mothers = (ProcessStateChanged,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "processStateEvent",
        "event": "process unlocked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of process unlocked event",
        "classDescription": "class contained all basic information/functinality of a process unlocked event"
    }
