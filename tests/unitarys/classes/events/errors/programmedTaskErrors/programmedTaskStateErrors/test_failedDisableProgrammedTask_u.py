"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskStateErrors.failedDisableProgrammedTask import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDisableProgrammedTask_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDisableProgrammedTask

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDisableProgrammedTask
    target = ProgrammedTaskTarget()
    mothers = (ProgrammedTaskStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "programmedTaskStateError",
        "event": "failed disable programmed task",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed disable programmed task error",
        "classDescription": "class contained all basic information/functinality of a failed disable programmed task error"
    }
