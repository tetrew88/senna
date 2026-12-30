"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerOperationErrors.failedStartProgrammedTaskManager import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedStartProgrammedTaskManager_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedStartProgrammedTaskManager

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedStartProgrammedTaskManager
    target = ProgrammedTaskManagerTarget()
    mothers = (ProgrammedTaskManagerOperationError,)
    defaultValues = {
        "programmedTaskManagerOperation": "start",
        "eventType": "programmedTaskManagerOperationError",
        "event": "failed start programmed task manager",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed start programmed task manager error",
        "classDescription": "class contained all basic information/functinality of a failed start programmed task manager error"
    }
