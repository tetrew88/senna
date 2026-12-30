"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskLifeCycleErrors.failedCreateProgrammedTask import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCreateProgrammedTask_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCreateProgrammedTask

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCreateProgrammedTask
    target = ProgrammedTaskTarget()
    mothers = (ProgrammedTaskLifeCycleError,)
    defaultValues = {
        "eventType": "programmedTaskLifeCycleError",
        "event": "failed create programmed task",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed create programmed task error",
        "classDescription": "class contained all basic information/functinality of a failed create programmed task error"
    }
