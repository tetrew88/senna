"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileStorageErrors.failedRegisterSecretKeyFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRegisterSecretKeyFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRegisterSecretKeyFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRegisterSecretKeyFile
    target = SecretKeyFileTarget()
    mothers = (FailedRegisterFile, SecretKeyFileStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "secretKeyFileStorageError",
        "event": "failed register secret key file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed register secret key file error",
        "classDescription": "class contained all basic information/functinality of a failed register secret key file error"
    }
