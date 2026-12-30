"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskStateErrors.failedChangeProgrammedTaskState import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeProgrammedTaskState_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeProgrammedTaskState

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeProgrammedTaskState
    target = ProgrammedTaskTarget()
    mothers = (ProgrammedTaskStateError,)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "programmedTaskStateError",
        "event": "failed change programmed task state",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change programmed task state error",
        "classDescription": "class contained all basic information/functinality of a failed change programmed task state error"
    }
