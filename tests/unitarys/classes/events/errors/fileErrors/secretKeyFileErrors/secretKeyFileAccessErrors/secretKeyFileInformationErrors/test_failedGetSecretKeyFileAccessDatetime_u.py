"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileAccessErrors.secretKeyFileInformationErrors.failedGetSecretKeyFileAccessDatetime import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetSecretKeyFileAccessDatetime_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetSecretKeyFileAccessDatetime

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetSecretKeyFileAccessDatetime
    target = SecretKeyFileTarget()
    mothers = (FailedGetFileAccessDatetime, SecretKeyFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "secretKeyFileInformationError",
        "event": "failed get secret key file access datetime",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get secret key file access datetime error",
        "classDescription": "class contained all basic information/functinality of a failed get secret key file access datetime error"
    }
