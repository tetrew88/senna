"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskComparisonErrors.incompatibleProgrammedTaskComparison import *
from tests.commons.commonOperationTests_u import *

class Test_incompatibleProgrammedTaskComparison_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the IncompatibleProgrammedTaskComparison

            heritage:
                CommonComparisonTests_u
    """

    eventClass = IncompatibleProgrammedTaskComparison
    target = ProgrammedTaskTarget()
    mothers = (ProgrammedTaskComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "programmedTaskComparisonError",
        "event": "incompatible programmed task comparison",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of incompatible programmed task comparison error",
        "classDescription": "class contained all basic information/functinality of an incompatible programmed task comparison error"
    }
