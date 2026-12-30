"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorComparisonErrors.failedCheckProgrammedTaskMonitorEquality import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckProgrammedTaskMonitorEquality_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckProgrammedTaskMonitorEquality

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckProgrammedTaskMonitorEquality
    target = ProgrammedTaskMonitorTarget()
    mothers = (FailedCheckMonitorEquality, ProgrammedTaskMonitorComparisonError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "programmedTaskMonitorComparisonError",
        "event": "failed check programmed task monitor equality",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check programmed task monitor equality error",
        "classDescription": "class contained all basic information/functinality of a failed check programmed task monitor equality error"
    }
