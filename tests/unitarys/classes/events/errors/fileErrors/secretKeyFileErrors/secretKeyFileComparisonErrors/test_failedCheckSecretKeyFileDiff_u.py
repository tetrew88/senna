"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileComparisonErrors.failedCheckSecretKeyFileDiff import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckSecretKeyFileDiff_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckSecretKeyFileDiff

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckSecretKeyFileDiff
    target = SecretKeyFileTarget()
    mothers = (FailedCheckFileDiff, SecretKeyFileComparisonError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "secretKeyFileComparisonError",
        "event": "failed check secret key file diff",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check secret key file diff error",
        "classDescription": "class contained all basic information/functinality of a failed check secret key file diff error"
    }
