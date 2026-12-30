"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskOperationErrors.failedStartProgrammedTask import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedStartProgrammedTask_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedStartProgrammedTask

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedStartProgrammedTask
    target = ProgrammedTaskTarget()
    mothers = (ProgrammedTaskOperationError,)
    defaultValues = {
        "programmedTaskOperation": "start",
        "eventType": "programmedTaskOperationError",
        "event": "failed start programmed task",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed start programmed task error",
        "classDescription": "class contained all basic information/functinality of a failed start programmed task error"
    }
