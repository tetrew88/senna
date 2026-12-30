"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerStateEvents.programmedTaskManagerUnlocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskManagerUnlocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskManagerUnlocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskManagerUnlocked
    target = ProgrammedTaskManagerTarget()
    mothers = (ProgrammedTaskManagerStateChanged,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "programmedTaskManagerStateEvent",
        "event": "programmed task manager unlocked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task manager unlocked event",
        "classDescription": "class contained all basic information/functinality of a programmed task manager unlocked event"
    }
