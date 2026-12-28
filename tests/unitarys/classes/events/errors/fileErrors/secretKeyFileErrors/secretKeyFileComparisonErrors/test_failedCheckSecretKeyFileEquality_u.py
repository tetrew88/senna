"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileComparisonErrors.failedCheckSecretKeyFileEquality import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckSecretKeyFileEquality_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckSecretKeyFileEquality

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckSecretKeyFileEquality
    target = SecretKeyFileTarget()
    mothers = (FailedCheckFileEquality, SecretKeyFileComparisonError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "secretKeyFileComparisonError",
        "event": "failed check secret key file equality",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check secret key file equality error",
        "classDescription": "class contained all basic information/functinality of a failed check secret key file equality error"
    }
