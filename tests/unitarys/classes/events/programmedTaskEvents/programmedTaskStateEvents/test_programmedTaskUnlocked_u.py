"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskStateEvents.programmedTaskUnlocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskUnlocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskUnlocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskUnlocked
    target = ProgrammedTaskTarget()
    mothers = (ProgrammedTaskStateChanged,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "programmedTaskStateEvent",
        "event": "programmed task unlocked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task unlocked event",
        "classDescription": "class contained all basic information/functinality of a programmed task unlocked event"
    }
