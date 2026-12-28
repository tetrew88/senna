"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileAccessErrors.secretKeyFileInformationErrors.failedGetSecretKeyFileDirectory import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetSecretKeyFileDirectory_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetSecretKeyFileDirectory

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetSecretKeyFileDirectory
    target = SecretKeyFileTarget()
    mothers = (FailedGetFileDirectory, SecretKeyFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "secretKeyFileInformationError",
        "event": "failed get secret key file directory",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get secret key file directory error",
        "classDescription": "class contained all basic information/functinality of a failed get secret key file directory error"
    }
