"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageStorageErrors.failedUnregisterSystemStockage import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnregisterSystemStockage_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnregisterSystemStockage

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnregisterSystemStockage
    target = SystemStockageTarget()
    mothers = (FailedUnregisterSystemComponent, FailedUnregisterFolder, SystemStockageStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "systemStockageStorageError",
        "event": "failed unregister system stockage",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unregister system stockage error",
        "classDescription": "class contained all basic information/functinality of a failed unregister system stockage error"
    }
