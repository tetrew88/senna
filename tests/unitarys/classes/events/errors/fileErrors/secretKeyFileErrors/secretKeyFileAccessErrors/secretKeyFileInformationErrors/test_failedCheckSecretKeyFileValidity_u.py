"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileAccessErrors.secretKeyFileInformationErrors.failedCheckSecretKeyFileValidity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckSecretKeyFileValidity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckSecretKeyFileValidity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckSecretKeyFileValidity
    target = SecretKeyFileTarget()
    mothers = (SecretKeyFileInformationError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "check",
        "eventType": "secretKeyFileInformationError",
        "event": "failed check secret key file validity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check secret key file validity error",
        "classDescription": "class contained all basic information/functinality of a failed check secret key file validity error"
    }
