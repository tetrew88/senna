"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerAccessErrors.programmedTaskManagerAccessError import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskManagerAccessError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskManagerAccessError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskManagerAccessError
    target = ProgrammedTaskManagerTarget()
    mothers = (ClassAccessError, ProgrammedTaskManagerError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "programmedTaskManagerAccessError",
        "event": "programmed task manager access error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of programmed task manager access error",
        "classDescription": "class contained all basic information/functinality of all programmed task manager access error of the core"
    }
