"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorComparisonErrors.incompatibleProgrammedTaskMonitorComparison import *
from tests.commons.commonOperationTests_u import *

class Test_incompatibleProgrammedTaskMonitorComparison_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the IncompatibleProgrammedTaskMonitorComparison

            heritage:
                CommonComparisonTests_u
    """

    eventClass = IncompatibleProgrammedTaskMonitorComparison
    target = ProgrammedTaskMonitorTarget()
    mothers = (IncompatibleMonitorComparison, ProgrammedTaskMonitorComparisonError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "programmedTaskMonitorComparisonError",
        "event": "incompatible programmed task monitor comparison",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of incompatible programmed task monitor comparison error",
        "classDescription": "class contained all basic information/functinality of an incompatible programmed task monitor comparison error"
    }
