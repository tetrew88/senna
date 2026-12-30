"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorComparisonErrors.failedCheckProgrammedTaskMonitorDiff import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckProgrammedTaskMonitorDiff_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckProgrammedTaskMonitorDiff

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckProgrammedTaskMonitorDiff
    target = ProgrammedTaskMonitorTarget()
    mothers = (FailedCheckMonitorDiff, ProgrammedTaskMonitorComparisonError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "programmedTaskMonitorComparisonError",
        "event": "failed check programmed task monitor diff",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check programmed task monitor diff error",
        "classDescription": "class contained all basic information/functinality of a failed check programmed task monitor diff error"
    }
