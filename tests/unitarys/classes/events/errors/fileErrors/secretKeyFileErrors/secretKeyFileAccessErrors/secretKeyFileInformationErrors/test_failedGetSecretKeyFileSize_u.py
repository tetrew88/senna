"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileAccessErrors.secretKeyFileInformationErrors.failedGetSecretKeyFileSize import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetSecretKeyFileSize_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetSecretKeyFileSize

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetSecretKeyFileSize
    target = SecretKeyFileTarget()
    mothers = (FailedGetFileSize, SecretKeyFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "secretKeyFileInformationError",
        "event": "failed get secret key file size",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get secret key file size error",
        "classDescription": "class contained all basic information/functinality of a failed get secret key file size error"
    }
