"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageStorageErrors.failedSaveElementStorage import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSaveElementStorage_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSaveElementStorage

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSaveElementStorage
    target = ElementStorageTarget()
    mothers = (ElementStorageStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "elementStorageStorageError",
        "event": "failed save element storage",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed save element storage error",
        "classDescription": "class contained all basic information/functinality of a failed save element storage error"
    }