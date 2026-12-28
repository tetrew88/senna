"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileAccessErrors.secretKeyFileInformationErrors.failedGetSecretKeyFileFingerprint import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetSecretKeyFileFingerprint_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetSecretKeyFileFingerprint

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetSecretKeyFileFingerprint
    target = SecretKeyFileTarget()
    mothers = (SecretKeyFileInformationError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "secretKeyFileInformationError",
        "event": "failed get secret key file fingerprint",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get secret key file fingerprint error",
        "classDescription": "class contained all basic information/functinality of a failed get secret key file fingerprint error"
    }
