"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationComparisonErrors.failedCheckPersonAuthorizationDiff import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckPersonAuthorizationDiff_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckPersonAuthorizationDiff

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckPersonAuthorizationDiff
    target = PersonAuthorizationTarget()
    mothers = (PersonAuthorizationComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "personAuthorizationComparisonError",
        "event": "failed check person authorization diff",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check person authorization diff error",
        "classDescription": "class contained all basic information/functinality of a failed check person authorization diff error"
    }
