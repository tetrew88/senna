"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileAccessErrors.secretKeyFileInformationErrors.failedGetSecretKeyFileRealPath import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetSecretKeyFileRealPath_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetSecretKeyFileRealPath

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetSecretKeyFileRealPath
    target = SecretKeyFileTarget()
    mothers = (FailedGetFileRealPath, SecretKeyFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "secretKeyFileInformationError",
        "event": "failed get secret key file real path",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get secret key file real path error",
        "classDescription": "class contained all basic information/functinality of a failed get secret key file real path error"
    }
