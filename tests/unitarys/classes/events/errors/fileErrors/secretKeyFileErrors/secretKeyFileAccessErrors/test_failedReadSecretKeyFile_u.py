"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileAccessErrors.failedReadSecretKeyFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedReadSecretKeyFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedReadSecretKeyFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedReadSecretKeyFile
    target = SecretKeyFileTarget()
    mothers = (FailedReadFile, SecretKeyFileAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "secretKeyFileAccessError",
        "event": "failed read secret key file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed read secret key file error",
        "classDescription": "class contained all basic information/functinality of a failed read secret key file error"
    }
