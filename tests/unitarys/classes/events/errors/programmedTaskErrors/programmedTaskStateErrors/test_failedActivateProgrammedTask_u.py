"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskStateErrors.failedActivateProgrammedTask import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedActivateProgrammedTask_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedActivateProgrammedTask

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedActivateProgrammedTask
    target = ProgrammedTaskTarget()
    mothers = (ProgrammedTaskStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "programmedTaskStateError",
        "event": "failed activate programmed task",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed activate programmed task error",
        "classDescription": "class contained all basic information/functinality of a failed activate programmed task error"
    }
