"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageStorageErrors.failedLoadElementStorage import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLoadElementStorage_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLoadElementStorage

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLoadElementStorage
    target = ElementStorageTarget()
    mothers = (ElementStorageStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "elementStorageStorageError",
        "event": "failed load element storage",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed load element storage error",
        "classDescription": "class contained all basic information/functinality of a failed load element storage error"
    }