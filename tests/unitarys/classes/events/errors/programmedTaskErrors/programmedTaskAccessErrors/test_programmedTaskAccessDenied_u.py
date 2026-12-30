"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskAccessErrors.programmedTaskAccessDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskAccessDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskAccessDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskAccessDenied
    target = ProgrammedTaskTarget()
    mothers = (ProgrammedTaskAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "programmedTaskAccessError",
        "event": "programmed task access denied",
        "eventCode": 403,
        "eventLevel": 3,
        "description": "instance of programmed task access denied error",
        "classDescription": "class contained all basic information/functinality of a programmed task access denied error"
    }
