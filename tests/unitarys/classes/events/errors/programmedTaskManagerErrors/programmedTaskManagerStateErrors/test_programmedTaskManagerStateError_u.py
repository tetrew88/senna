"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerStateErrors.programmedTaskManagerStateError import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskManagerStateError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskManagerStateError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskManagerStateError
    target = ProgrammedTaskManagerTarget()
    mothers = (ClassStateError, ProgrammedTaskManagerError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "programmedTaskManagerStateError",
        "event": "programmed task manager state error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task manager state error",
        "classDescription": "class contained all basic information/functinality of all programmed task manager state error of the core"
    }
