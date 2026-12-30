"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskStateEvents.programmedTaskLocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskLocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskLocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskLocked
    target = ProgrammedTaskTarget()
    mothers = (ProgrammedTaskStateChanged,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "programmedTaskStateEvent",
        "event": "programmed task locked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task locked event",
        "classDescription": "class contained all basic information/functinality of a programmed task locked event"
    }
