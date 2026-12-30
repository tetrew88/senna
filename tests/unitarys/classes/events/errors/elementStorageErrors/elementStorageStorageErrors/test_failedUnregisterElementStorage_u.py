"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageStorageErrors.failedUnregisterElementStorage import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnregisterElementStorage_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnregisterElementStorage

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnregisterElementStorage
    target = ElementStorageTarget()
    mothers = (ElementStorageStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "elementStorageStorageError",
        "event": "failed unregister element storage",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unregister element storage error",
        "classDescription": "class contained all basic information/functinality of a failed unregister element storage error"
    }