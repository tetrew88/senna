"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerAccessErrors.programmedTaskManagerAccessDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskManagerAccessDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskManagerAccessDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskManagerAccessDenied
    target = ProgrammedTaskManagerTarget()
    mothers = (ProgrammedTaskManagerAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "programmedTaskManagerAccessError",
        "event": "programmed task manager access denied",
        "eventCode": 403,
        "eventLevel": 3,
        "description": "instance of programmed task manager access denied error",
        "classDescription": "class contained all basic information/functinality of a programmed task manager access denied error"
    }
