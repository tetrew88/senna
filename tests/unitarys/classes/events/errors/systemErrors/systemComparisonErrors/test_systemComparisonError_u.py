"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComparisonErrors.systemComparisonError import *
from tests.commons.commonOperationTests_u import *

class Test_systemComparisonError_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the SystemComparisonError

            heritage:
                CommonComparisonTests_u
    """

    eventClass = SystemComparisonError
    target = SystemTarget()
    mothers = (ClassComparisonError, SystemError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "systemComparisonError",
        "event": "system comparison error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of system comparison error",
        "classDescription": "class contained all basic information/functinality of all system comparison error of the core"
    }
