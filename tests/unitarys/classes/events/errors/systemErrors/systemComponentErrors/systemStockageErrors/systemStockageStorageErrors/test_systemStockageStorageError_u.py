"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageStorageErrors.systemStockageStorageError import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemStockageStorageError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemStockageStorageError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemStockageStorageError
    target = SystemStockageTarget()
    mothers = (SystemComponentStorageError, FolderStorageError, SystemStockageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "systemStockageStorageError",
        "event": "system stockage storage error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of system stockage storage error",
        "classDescription": "class contained all basic information/functinality of a system stockage storage error"
    }
