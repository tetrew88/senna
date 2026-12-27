"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classComparisonErrors.failedCheckClassEquality import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckClassEquality_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckClassEquality

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckClassEquality
    target = MainClassTarget()
    mothers = (ClassComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "classComparisonError",
        "event": "failed check class equality",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check class equality error",
        "classDescription": "class contained all basic information/functinality of a failed check class equality error"
    }
