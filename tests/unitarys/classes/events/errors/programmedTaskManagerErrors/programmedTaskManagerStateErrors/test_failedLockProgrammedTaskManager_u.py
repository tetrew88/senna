"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerStateErrors.failedLockProgrammedTaskManager import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLockProgrammedTaskManager_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLockProgrammedTaskManager

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLockProgrammedTaskManager
    target = ProgrammedTaskManagerTarget()
    mothers = (ProgrammedTaskManagerStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "programmedTaskManagerStateError",
        "event": "failed lock programmed task manager",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed lock programmed task manager error",
        "classDescription": "class contained all basic information/functinality of a failed lock programmed task manager error"
    }
