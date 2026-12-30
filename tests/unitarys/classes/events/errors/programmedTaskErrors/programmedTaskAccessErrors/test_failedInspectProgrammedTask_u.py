"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskAccessErrors.failedInspectProgrammedTask import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInspectProgrammedTask_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInspectProgrammedTask

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInspectProgrammedTask
    target = ProgrammedTaskTarget()
    mothers = (ProgrammedTaskAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "programmedTaskAccessError",
        "event": "failed inspect programmed task",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed inspect programmed task error",
        "classDescription": "class contained all basic information/functinality of a failed inspect programmed task error"
    }
