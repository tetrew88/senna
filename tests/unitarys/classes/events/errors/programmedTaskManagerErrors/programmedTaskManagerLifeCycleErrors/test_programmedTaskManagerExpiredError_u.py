"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerLifeCycleErrors.programmedTaskManagerExpiredError import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskManagerExpiredError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskManagerExpiredError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskManagerExpiredError
    target = ProgrammedTaskManagerTarget()
    mothers = (ProgrammedTaskManagerLifeCycleError,)
    defaultValues = {
        "eventType": "programmedTaskManagerLifeCycleError",
        "event": "programmed task manager expired error",
        "eventCode": 410,
        "eventLevel": 2,
        "description": "instance of programmed task manager expired error",
        "classDescription": "class contained all basic information/functinality of a programmed task manager expired error"
    }
