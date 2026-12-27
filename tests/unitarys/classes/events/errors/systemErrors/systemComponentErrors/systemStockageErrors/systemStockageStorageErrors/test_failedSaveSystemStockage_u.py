"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageStorageErrors.failedSaveSystemStockage import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSaveSystemStockage_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSaveSystemStockage

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSaveSystemStockage
    target = SystemStockageTarget()
    mothers = (FailedSaveSystemComponent, FailedSaveFolder, SystemStockageStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "systemStockageStorageError",
        "event": "failed save system stockage",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed save system stockage error",
        "classDescription": "class contained all basic information/functinality of a failed save system stockage error"
    }
