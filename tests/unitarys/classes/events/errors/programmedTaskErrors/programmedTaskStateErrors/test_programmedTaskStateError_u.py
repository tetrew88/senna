"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskStateErrors.programmedTaskStateError import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskStateError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskStateError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskStateError
    target = ProgrammedTaskTarget()
    mothers = (ClassStateError, ProgrammedTaskError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "programmedTaskStateError",
        "event": "programmed task state error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task state error",
        "classDescription": "class contained all basic information/functinality of all programmed task state error of the core"
    }
