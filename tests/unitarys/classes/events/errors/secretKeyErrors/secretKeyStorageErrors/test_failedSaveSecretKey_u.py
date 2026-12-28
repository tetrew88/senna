"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyStorageErrors.failedSaveSecretKey import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSaveSecretKey_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSaveSecretKey

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSaveSecretKey
    target = SecretKeyTarget()
    mothers = (SecretKeyStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "secretKeyStorageError",
        "event": "failed save secret key",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed save secret key error",
        "classDescription": "class contained all basic information/functinality of a failed save secret key error"
    }
