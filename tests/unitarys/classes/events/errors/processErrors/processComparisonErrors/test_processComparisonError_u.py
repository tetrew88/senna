"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processComparisonErrors.processComparisonError import *
from tests.commons.commonOperationTests_u import *

class Test_processComparisonError_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the ProcessComparisonError

            heritage:
                CommonComparisonTests_u
    """

    eventClass = ProcessComparisonError
    target = ProcessTarget()
    mothers = (ClassComparisonError, ProcessError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "processComparisonError",
        "event": "process comparison error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of process comparison error",
        "classDescription": "class contained all basic information/functinality of all process comparison error of the core"
    }
