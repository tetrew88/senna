"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileAccessErrors.secretKeyFileInformationErrors.failedCheckSecretKeyFileExistence import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckSecretKeyFileExistence_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckSecretKeyFileExistence

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckSecretKeyFileExistence
    target = SecretKeyFileTarget()
    mothers = (FailedCheckFileExistence, SecretKeyFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "check",
        "eventType": "secretKeyFileInformationError",
        "event": "failed check secret key file existence",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check secret key file existence error",
        "classDescription": "class contained all basic information/functinality of a failed check secret key file existence error"
    }
