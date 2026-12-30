"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskStateErrors.programmedTaskActiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskActiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskActiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskActiveError
    target = ProgrammedTaskTarget()
    mothers = (ProgrammedTaskStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "programmedTaskStateError",
        "event": "programmed task active error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of programmed task active error",
        "classDescription": "class contained all basic information/functinality of a programmed task active error"
    }
