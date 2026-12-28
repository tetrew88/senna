"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modComparisonErrors.failedCheckModDiff import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckModDiff_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckModDiff

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckModDiff
    target = ModTarget()
    mothers = (ModComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "modComparisonError",
        "event": "failed check mod diff",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check mod diff error",
        "classDescription": "class contained all basic information/functinality of a failed check mod diff error"
    }
