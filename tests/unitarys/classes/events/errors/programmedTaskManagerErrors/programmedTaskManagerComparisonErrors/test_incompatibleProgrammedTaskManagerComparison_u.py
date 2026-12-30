"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerComparisonErrors.incompatibleProgrammedTaskManagerComparison import *
from tests.commons.commonOperationTests_u import *

class Test_incompatibleProgrammedTaskManagerComparison_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the IncompatibleProgrammedTaskManagerComparison

            heritage:
                CommonComparisonTests_u
    """

    eventClass = IncompatibleProgrammedTaskManagerComparison
    target = ProgrammedTaskManagerTarget()
    mothers = (ProgrammedTaskManagerComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "programmedTaskManagerComparisonError",
        "event": "incompatible programmed task manager comparison",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of incompatible programmed task manager comparison error",
        "classDescription": "class contained all basic information/functinality of an incompatible programmed task manager comparison error"
    }
