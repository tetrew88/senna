"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileComparisonErrors.failedCheckJsonFileEquality import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckJsonFileEquality_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckJsonFileEquality

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckJsonFileEquality
    target = JsonFileTarget()
    mothers = (FailedCheckFileEquality, JsonFileComparisonError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "jsonFileComparisonError",
        "event": "failed check json file equality",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check json file equality error",
        "classDescription": "class contained all basic information/functinality of a failed check json file equality error"
    }
