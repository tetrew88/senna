"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationComparisonErrors.failedCheckPersonAuthorizationEquality import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckPersonAuthorizationEquality_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckPersonAuthorizationEquality

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckPersonAuthorizationEquality
    target = PersonAuthorizationTarget()
    mothers = (PersonAuthorizationComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "personAuthorizationComparisonError",
        "event": "failed check person authorization equality",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check person authorization equality error",
        "classDescription": "class contained all basic information/functinality of a failed check person authorization equality error"
    }
