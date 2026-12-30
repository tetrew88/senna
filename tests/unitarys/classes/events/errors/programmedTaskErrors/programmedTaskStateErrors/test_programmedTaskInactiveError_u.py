"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskStateErrors.programmedTaskInactiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskInactiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskInactiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskInactiveError
    target = ProgrammedTaskTarget()
    mothers = (ProgrammedTaskStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "programmedTaskStateError",
        "event": "programmed task inactive error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of programmed task inactive error",
        "classDescription": "class contained all basic information/functinality of a programmed task inactive error"
    }
