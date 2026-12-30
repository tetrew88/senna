"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskStateErrors.programmedTaskReadOnlyError import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskReadOnlyError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskReadOnlyError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskReadOnlyError
    target = ProgrammedTaskTarget()
    mothers = (ProgrammedTaskStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "programmedTaskStateError",
        "event": "programmed task read only error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of programmed task read only error",
        "classDescription": "class contained all basic information/functinality of a programmed task read only error"
    }
