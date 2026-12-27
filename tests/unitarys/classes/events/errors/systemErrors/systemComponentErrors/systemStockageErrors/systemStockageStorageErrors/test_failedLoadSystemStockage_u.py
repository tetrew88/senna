"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageStorageErrors.failedLoadSystemStockage import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLoadSystemStockage_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLoadSystemStockage

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLoadSystemStockage
    target = SystemStockageTarget()
    mothers = (FailedLoadSystemComponent, FailedLoadFolder, SystemStockageStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "systemStockageStorageError",
        "event": "failed load system stockage",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed load system stockage error",
        "classDescription": "class contained all basic information/functinality of a failed load system stockage error"
    }
