"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageStorageErrors.failedRegisterElementStorage import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRegisterElementStorage_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRegisterElementStorage

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRegisterElementStorage
    target = ElementStorageTarget()
    mothers = (ElementStorageStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "elementStorageStorageError",
        "event": "failed register element storage",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed register element storage error",
        "classDescription": "class contained all basic information/functinality of a failed register element storage error"
    }