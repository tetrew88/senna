"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyComparisonErrors.failedCheckSecretKeyEquality import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckSecretKeyEquality_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckSecretKeyEquality

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckSecretKeyEquality
    target = SecretKeyTarget()
    mothers = (SecretKeyComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "secretKeyComparisonError",
        "event": "failed check secret key equality",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check secret key equality error",
        "classDescription": "class contained all basic information/functinality of a failed check secret key equality error"
    }
