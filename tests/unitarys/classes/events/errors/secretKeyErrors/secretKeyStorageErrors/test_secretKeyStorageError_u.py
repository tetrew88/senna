"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyStorageErrors.secretKeyStorageError import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyStorageError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyStorageError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyStorageError
    target = SecretKeyTarget()
    mothers = (ClassStorageError, SecretKeyError)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "secretKeyStorageError",
        "event": "secret key storage error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of secret key storage error",
        "classDescription": "class contained all basic information/functinality of all secret key storage error of the core"
    }
