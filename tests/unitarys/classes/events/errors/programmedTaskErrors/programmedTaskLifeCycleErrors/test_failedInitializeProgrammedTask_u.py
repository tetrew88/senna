"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskLifeCycleErrors.failedInitializeProgrammedTask import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInitializeProgrammedTask_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInitializeProgrammedTask

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInitializeProgrammedTask
    target = ProgrammedTaskTarget()
    mothers = (ProgrammedTaskLifeCycleError,)
    defaultValues = {
        "eventType": "programmedTaskLifeCycleError",
        "event": "failed initialize programmed task",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed initialize programmed task error",
        "classDescription": "class contained all basic information/functinality of a failed initialize programmed task error"
    }
