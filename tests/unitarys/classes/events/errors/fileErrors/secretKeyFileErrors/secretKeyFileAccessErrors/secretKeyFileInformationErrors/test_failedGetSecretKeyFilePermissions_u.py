"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileAccessErrors.secretKeyFileInformationErrors.failedGetSecretKeyFilePermissions import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetSecretKeyFilePermissions_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetSecretKeyFilePermissions

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetSecretKeyFilePermissions
    target = SecretKeyFileTarget()
    mothers = (FailedGetFilePermissions, SecretKeyFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "secretKeyFileInformationError",
        "event": "failed get secret key file permissions",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get secret key file permissions error",
        "classDescription": "class contained all basic information/functinality of a failed get secret key file permissions error"
    }
