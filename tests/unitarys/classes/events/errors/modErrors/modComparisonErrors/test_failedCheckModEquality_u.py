"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modComparisonErrors.failedCheckModEquality import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckModEquality_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckModEquality

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckModEquality
    target = ModTarget()
    mothers = (ModComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "modComparisonError",
        "event": "failed check mod equality",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check mod equality error",
        "classDescription": "class contained all basic information/functinality of a failed check mod equality error"
    }
