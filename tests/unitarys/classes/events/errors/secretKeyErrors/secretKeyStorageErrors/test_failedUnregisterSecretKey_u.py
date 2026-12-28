"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyStorageErrors.failedUnregisterSecretKey import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnregisterSecretKey_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnregisterSecretKey

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnregisterSecretKey
    target = SecretKeyTarget()
    mothers = (SecretKeyStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "secretKeyStorageError",
        "event": "failed unregister secret key",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unregister secret key error",
        "classDescription": "class contained all basic information/functinality of a failed unregister secret key error"
    }
