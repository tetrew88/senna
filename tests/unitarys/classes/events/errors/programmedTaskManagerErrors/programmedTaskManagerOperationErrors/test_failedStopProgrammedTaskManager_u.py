"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerOperationErrors.failedStopProgrammedTaskManager import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedStopProgrammedTaskManager_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedStopProgrammedTaskManager

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedStopProgrammedTaskManager
    target = ProgrammedTaskManagerTarget()
    mothers = (ProgrammedTaskManagerOperationError,)
    defaultValues = {
        "programmedTaskManagerOperation": "stop",
        "eventType": "programmedTaskManagerOperationError",
        "event": "failed stop programmed task manager",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed stop programmed task manager error",
        "classDescription": "class contained all basic information/functinality of a failed stop programmed task manager error"
    }
