"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerStateEvents.programmedTaskManagerLocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskManagerLocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskManagerLocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskManagerLocked
    target = ProgrammedTaskManagerTarget()
    mothers = (ProgrammedTaskManagerStateChanged,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "programmedTaskManagerStateEvent",
        "event": "programmed task manager locked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task manager locked event",
        "classDescription": "class contained all basic information/functinality of a programmed task manager locked event"
    }
