"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerOperationErrors.programmedTaskManagerOperationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskManagerOperationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskManagerOperationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskManagerOperationError
    target = ProgrammedTaskManagerTarget()
    mothers = (ProgrammedTaskManagerOperationEvent, ProgrammedTaskManagerError)
    defaultValues = {
        "programmedTaskManagerOperation": "",
        "eventType": "programmedTaskManagerOperationError",
        "event": "programmed task manager operation error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task manager operation error",
        "classDescription": "class contained all basic information/functinality of all programmed task manager operation error of the core"
    }
