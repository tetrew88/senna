"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskStateErrors.failedChangeProgrammedTaskPriority import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeProgrammedTaskPriority_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeProgrammedTaskPriority

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeProgrammedTaskPriority
    target = ProgrammedTaskTarget()
    mothers = (ProgrammedTaskStateError,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "programmedTaskStateError",
        "event": "failed change programmed task priority",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change programmed task priority error",
        "classDescription": "class contained all basic information/functinality of a failed change programmed task priority error"
    }
