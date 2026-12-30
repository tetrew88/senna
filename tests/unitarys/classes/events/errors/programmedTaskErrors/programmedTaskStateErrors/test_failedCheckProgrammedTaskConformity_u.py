"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskStateErrors.failedCheckProgrammedTaskConformity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckProgrammedTaskConformity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckProgrammedTaskConformity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckProgrammedTaskConformity
    target = ProgrammedTaskTarget()
    mothers = (ProgrammedTaskStateError,)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "programmedTaskStateError",
        "event": "failed check programmed task conformity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check programmed task conformity error",
        "classDescription": "class contained all basic information/functinality of a failed check programmed task conformity error"
    }
