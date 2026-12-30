"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskAccessErrors.programmedTaskAccessError import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskAccessError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskAccessError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskAccessError
    target = ProgrammedTaskTarget()
    mothers = (ClassAccessError, ProgrammedTaskError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "programmedTaskAccessError",
        "event": "programmed task access error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of programmed task access error",
        "classDescription": "class contained all basic information/functinality of all programmed task access error of the core"
    }
