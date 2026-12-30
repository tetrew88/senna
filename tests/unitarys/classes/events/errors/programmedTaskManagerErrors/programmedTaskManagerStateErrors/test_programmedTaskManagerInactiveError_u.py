"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerStateErrors.programmedTaskManagerInactiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskManagerInactiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskManagerInactiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskManagerInactiveError
    target = ProgrammedTaskManagerTarget()
    mothers = (ProgrammedTaskManagerStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "programmedTaskManagerStateError",
        "event": "programmed task manager inactive error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of programmed task manager inactive error",
        "classDescription": "class contained all basic information/functinality of a programmed task manager inactive error"
    }
