"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classStorageErrors.failedLoadClass import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLoadClass_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLoadClass

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLoadClass
    target = MainClassTarget()
    mothers = (ClassStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "classStorageError",
        "event": "failed load class",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed load class error",
        "classDescription": "class contained all basic information/functinality of a failed load class error"
    }
