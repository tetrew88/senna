"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classStorageErrors.failedSaveClass import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSaveClass_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSaveClass

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSaveClass
    target = MainClassTarget()
    mothers = (ClassStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "classStorageError",
        "event": "failed save class",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed save class error",
        "classDescription": "class contained all basic information/functinality of a failed save class error"
    }
