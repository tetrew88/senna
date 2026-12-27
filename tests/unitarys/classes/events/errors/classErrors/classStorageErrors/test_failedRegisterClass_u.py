"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classStorageErrors.failedRegisterClass import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRegisterClass_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRegisterClass

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRegisterClass
    target = MainClassTarget()
    mothers = (ClassStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "classStorageError",
        "event": "failed register class",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed register class error",
        "classDescription": "class contained all basic information/functinality of a failed register class error"
    }
