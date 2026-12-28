"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileStorageErrors.failedSaveSecretKeyFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSaveSecretKeyFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSaveSecretKeyFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSaveSecretKeyFile
    target = SecretKeyFileTarget()
    mothers = (FailedSaveFile, SecretKeyFileStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "secretKeyFileStorageError",
        "event": "failed save secret key file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed save secret key file error",
        "classDescription": "class contained all basic information/functinality of a failed save secret key file error"
    }
