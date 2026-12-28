"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyComparisonErrors.failedCheckSecretKeyDiff import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckSecretKeyDiff_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckSecretKeyDiff

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckSecretKeyDiff
    target = SecretKeyTarget()
    mothers = (SecretKeyComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "secretKeyComparisonError",
        "event": "failed check secret key diff",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check secret key diff error",
        "classDescription": "class contained all basic information/functinality of a failed check secret key diff error"
    }
