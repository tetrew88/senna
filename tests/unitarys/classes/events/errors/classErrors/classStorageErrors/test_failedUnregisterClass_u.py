"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classStorageErrors.failedUnregisterClass import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnregisterClass_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnregisterClass

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnregisterClass
    target = MainClassTarget()
    mothers = (ClassStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "classStorageError",
        "event": "failed unregister class",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unregister class error",
        "classDescription": "class contained all basic information/functinality of a failed unregister class error"
    }
