"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileComparisonErrors.failedCheckFileEquality import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckFileEquality_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckFileEquality

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckFileEquality
    target = FileTarget()
    mothers = (FileComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "fileComparisonError",
        "event": "failed check file equality",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check file equality error",
        "classDescription": "class contained all basic information/functinality of a failed check file equality error"
    }
