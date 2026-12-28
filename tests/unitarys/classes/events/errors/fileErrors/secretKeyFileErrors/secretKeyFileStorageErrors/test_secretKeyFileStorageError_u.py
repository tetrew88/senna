"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileStorageErrors.secretKeyFileStorageError import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyFileStorageError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyFileStorageError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyFileStorageError
    target = SecretKeyFileTarget()
    mothers = (FileStorageError, SecretKeyFileError)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "secretKeyFileStorageError",
        "event": "secret key file storage error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of secret key file storage error",
        "classDescription": "class contained all basic information/functinality of all secret key file storage error of the core"
    }
