"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileAccessErrors.secretKeyFileInformationErrors.failedGetSecretKeyFileName import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetSecretKeyFileName_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetSecretKeyFileName

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetSecretKeyFileName
    target = SecretKeyFileTarget()
    mothers = (FailedGetFileName, SecretKeyFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "secretKeyFileInformationError",
        "event": "failed get secret key file name",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get secret key file name error",
        "classDescription": "class contained all basic information/functinality of a failed get secret key file name error"
    }
