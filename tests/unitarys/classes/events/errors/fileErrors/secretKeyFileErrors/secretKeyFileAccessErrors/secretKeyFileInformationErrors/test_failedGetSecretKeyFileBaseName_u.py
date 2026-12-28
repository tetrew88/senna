"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileAccessErrors.secretKeyFileInformationErrors.failedGetSecretKeyFileBaseName import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetSecretKeyFileBaseName_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetSecretKeyFileBaseName

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetSecretKeyFileBaseName
    target = SecretKeyFileTarget()
    mothers = (FailedGetFileBaseName, SecretKeyFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "secretKeyFileInformationError",
        "event": "failed get secret key file base name",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get secret key file base name error",
        "classDescription": "class contained all basic information/functinality of a failed get secret key file base name error"
    }
