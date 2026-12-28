"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileAccessErrors.secretKeyFileInformationErrors.failedGetSecretKeyFileModificationDatetime import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetSecretKeyFileModificationDatetime_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetSecretKeyFileModificationDatetime

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetSecretKeyFileModificationDatetime
    target = SecretKeyFileTarget()
    mothers = (FailedGetFileModificationDatetime, SecretKeyFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "secretKeyFileInformationError",
        "event": "failed get secret key file modification datetime",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get secret key file modification datetime error",
        "classDescription": "class contained all basic information/functinality of a failed get secret key file modification datetime error"
    }
