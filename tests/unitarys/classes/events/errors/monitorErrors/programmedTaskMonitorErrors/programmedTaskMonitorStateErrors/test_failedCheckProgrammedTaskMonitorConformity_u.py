"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorStateErrors.failedCheckProgrammedTaskMonitorConformity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckProgrammedTaskMonitorConformity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckProgrammedTaskMonitorConformity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckProgrammedTaskMonitorConformity
    target = ProgrammedTaskMonitorTarget()
    mothers = (FailedCheckMonitorConformity, ProgrammedTaskMonitorStateError)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "programmedTaskMonitorStateError",
        "event": "failed check programmed task monitor conformity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check programmed task monitor conformity error",
        "classDescription": "class contained all basic information/functinality of a failed check programmed task monitor conformity error"
    }
