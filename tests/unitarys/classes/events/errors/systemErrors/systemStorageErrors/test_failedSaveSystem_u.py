"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemStorageErrors.failedSaveSystem import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSaveSystem_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSaveSystem

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSaveSystem
    target = SystemTarget()
    mothers = (SystemStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "systemStorageError",
        "event": "failed save system",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed save system error",
        "classDescription": "class contained all basic information/functinality of a failed save system error"
    }
