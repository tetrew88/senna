"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileAccessErrors.secretKeyFileInformationErrors.failedGetSecretKeyFileCreationDatetime import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetSecretKeyFileCreationDatetime_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetSecretKeyFileCreationDatetime

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetSecretKeyFileCreationDatetime
    target = SecretKeyFileTarget()
    mothers = (FailedGetFileCreationDatetime, SecretKeyFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "secretKeyFileInformationError",
        "event": "failed get secret key file creation datetime",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get secret key file creation datetime error",
        "classDescription": "class contained all basic information/functinality of a failed get secret key file creation datetime error"
    }
