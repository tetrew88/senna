"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramStorageErrors.ramStorageError import *
from tests.commons.commonTargetEventTests_u import *

class Test_ramStorageError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RamStorageError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RamStorageError
    target = RamTarget()
    mothers = (SystemStockageStorageError, RamError)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "ramStorageError",
        "event": "ram storage error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of ram storage error",
        "classDescription": "class contained all basic information/functinality of a ram storage error"
    }
