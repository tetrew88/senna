"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyStorageErrors.failedLoadSecretKey import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLoadSecretKey_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLoadSecretKey

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLoadSecretKey
    target = SecretKeyTarget()
    mothers = (SecretKeyStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "secretKeyStorageError",
        "event": "failed load secret key",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed load secret key error",
        "classDescription": "class contained all basic information/functinality of a failed load secret key error"
    }
