"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageStorageErrors.failedRegisterSystemStockage import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRegisterSystemStockage_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRegisterSystemStockage

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRegisterSystemStockage
    target = SystemStockageTarget()
    mothers = (FailedRegisterSystemComponent, FailedRegisterFolder, SystemStockageStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "systemStockageStorageError",
        "event": "failed register system stockage",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed register system stockage error",
        "classDescription": "class contained all basic information/functinality of a failed register system stockage error"
    }
