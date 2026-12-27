"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classComparisonErrors.failedCheckClassDiff import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckClassDiff_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckClassDiff

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckClassDiff
    target = MainClassTarget()
    mothers = (ClassComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "classComparisonError",
        "event": "failed check class diff",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check class diff error",
        "classDescription": "class contained all basic information/functinality of a failed check class diff error"
    }
