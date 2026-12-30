"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskLifeCycleErrors.failedCloneProgrammedTask import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCloneProgrammedTask_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCloneProgrammedTask

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCloneProgrammedTask
    target = ProgrammedTaskTarget()
    mothers = (ProgrammedTaskLifeCycleError,)
    defaultValues = {
        "eventType": "programmedTaskLifeCycleError",
        "event": "failed clone programmed task",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed clone programmed task error",
        "classDescription": "class contained all basic information/functinality of a failed clone programmed task error"
    }
