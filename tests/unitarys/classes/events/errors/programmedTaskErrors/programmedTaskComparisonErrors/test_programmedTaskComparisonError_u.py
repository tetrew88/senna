"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskComparisonErrors.programmedTaskComparisonError import *
from tests.commons.commonOperationTests_u import *

class Test_programmedTaskComparisonError_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskComparisonError

            heritage:
                CommonComparisonTests_u
    """

    eventClass = ProgrammedTaskComparisonError
    target = ProgrammedTaskTarget()
    mothers = (ClassComparisonError, ProgrammedTaskError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "programmedTaskComparisonError",
        "event": "programmed task comparison error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of programmed task comparison error",
        "classDescription": "class contained all basic information/functinality of all programmed task comparison error of the core"
    }
