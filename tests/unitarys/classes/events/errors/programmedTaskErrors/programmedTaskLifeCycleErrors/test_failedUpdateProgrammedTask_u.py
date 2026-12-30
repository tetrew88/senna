"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskLifeCycleErrors.failedUpdateProgrammedTask import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateProgrammedTask_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateProgrammedTask

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateProgrammedTask
    target = ProgrammedTaskTarget()
    mothers = (ProgrammedTaskLifeCycleError,)
    defaultValues = {
        "eventType": "programmedTaskLifeCycleError",
        "event": "failed update programmed task",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update programmed task error",
        "classDescription": "class contained all basic information/functinality of a failed update programmed task error"
    }
