"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerStateErrors.failedUnlockProgrammedTaskManager import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnlockProgrammedTaskManager_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnlockProgrammedTaskManager

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnlockProgrammedTaskManager
    target = ProgrammedTaskManagerTarget()
    mothers = (ProgrammedTaskManagerStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "programmedTaskManagerStateError",
        "event": "failed unlock programmed task manager",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unlock programmed task manager error",
        "classDescription": "class contained all basic information/functinality of a failed unlock programmed task manager error"
    }
