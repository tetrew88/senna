"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileAccessErrors.secretKeyFileInformationErrors.failedGetSecretKeyFileExtension import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetSecretKeyFileExtension_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetSecretKeyFileExtension

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetSecretKeyFileExtension
    target = SecretKeyFileTarget()
    mothers = (FailedGetFileExtension, SecretKeyFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "secretKeyFileInformationError",
        "event": "failed get secret key file extension",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get secret key file extension error",
        "classDescription": "class contained all basic information/functinality of a failed get secret key file extension error"
    }
