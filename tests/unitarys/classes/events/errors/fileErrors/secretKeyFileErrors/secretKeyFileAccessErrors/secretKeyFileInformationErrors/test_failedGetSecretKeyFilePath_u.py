"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileAccessErrors.secretKeyFileInformationErrors.failedGetSecretKeyFilePath import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetSecretKeyFilePath_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetSecretKeyFilePath

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetSecretKeyFilePath
    target = SecretKeyFileTarget()
    mothers = (FailedGetFilePath, SecretKeyFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "secretKeyFileInformationError",
        "event": "failed get secret key file path",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get secret key file path error",
        "classDescription": "class contained all basic information/functinality of a failed get secret key file path error"
    }
