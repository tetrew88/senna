"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerComparisonErrors.programmedTaskManagerComparisonError import *
from tests.commons.commonOperationTests_u import *

class Test_programmedTaskManagerComparisonError_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskManagerComparisonError

            heritage:
                CommonComparisonTests_u
    """

    eventClass = ProgrammedTaskManagerComparisonError
    target = ProgrammedTaskManagerTarget()
    mothers = (ClassComparisonError, ProgrammedTaskManagerError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "programmedTaskManagerComparisonError",
        "event": "programmed task manager comparison error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of programmed task manager comparison error",
        "classDescription": "class contained all basic information/functinality of all programmed task manager comparison error of the core"
    }
