"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerStateErrors.failedChangeProgrammedTaskManagerState import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeProgrammedTaskManagerState_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeProgrammedTaskManagerState

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeProgrammedTaskManagerState
    target = ProgrammedTaskManagerTarget()
    mothers = (ProgrammedTaskManagerStateError,)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "programmedTaskManagerStateError",
        "event": "failed change programmed task manager state",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change programmed task manager state error",
        "classDescription": "class contained all basic information/functinality of a failed change programmed task manager state error"
    }
