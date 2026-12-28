"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyStorageErrors.failedRegisterSecretKey import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRegisterSecretKey_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRegisterSecretKey

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRegisterSecretKey
    target = SecretKeyTarget()
    mothers = (SecretKeyStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "secretKeyStorageError",
        "event": "failed register secret key",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed register secret key error",
        "classDescription": "class contained all basic information/functinality of a failed register secret key error"
    }
