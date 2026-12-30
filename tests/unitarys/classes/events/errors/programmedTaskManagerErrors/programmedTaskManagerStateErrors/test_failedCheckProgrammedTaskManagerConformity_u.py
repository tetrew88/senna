"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerStateErrors.failedCheckProgrammedTaskManagerConformity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckProgrammedTaskManagerConformity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckProgrammedTaskManagerConformity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckProgrammedTaskManagerConformity
    target = ProgrammedTaskManagerTarget()
    mothers = (ProgrammedTaskManagerStateError,)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "programmedTaskManagerStateError",
        "event": "failed check programmed task manager conformity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check programmed task manager conformity error",
        "classDescription": "class contained all basic information/functinality of a failed check programmed task manager conformity error"
    }
