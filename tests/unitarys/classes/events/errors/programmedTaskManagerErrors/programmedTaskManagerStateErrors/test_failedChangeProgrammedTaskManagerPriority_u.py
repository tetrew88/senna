"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerStateErrors.failedChangeProgrammedTaskManagerPriority import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeProgrammedTaskManagerPriority_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeProgrammedTaskManagerPriority

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeProgrammedTaskManagerPriority
    target = ProgrammedTaskManagerTarget()
    mothers = (ProgrammedTaskManagerStateError,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "programmedTaskManagerStateError",
        "event": "failed change programmed task manager priority",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change programmed task manager priority error",
        "classDescription": "class contained all basic information/functinality of a failed change programmed task manager priority error"
    }
