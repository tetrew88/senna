"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileStorageErrors.failedUnregisterSecretKeyFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnregisterSecretKeyFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnregisterSecretKeyFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnregisterSecretKeyFile
    target = SecretKeyFileTarget()
    mothers = (FailedUnregisterFile, SecretKeyFileStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "secretKeyFileStorageError",
        "event": "failed unregister secret key file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unregister secret key file error",
        "classDescription": "class contained all basic information/functinality of a failed unregister secret key file error"
    }
