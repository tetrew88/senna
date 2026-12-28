"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileStorageErrors.failedLoadSecretKeyFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLoadSecretKeyFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLoadSecretKeyFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLoadSecretKeyFile
    target = SecretKeyFileTarget()
    mothers = (FailedLoadFile, SecretKeyFileStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "secretKeyFileStorageError",
        "event": "failed load secret key file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed load secret key file error",
        "classDescription": "class contained all basic information/functinality of a failed load secret key file error"
    }
