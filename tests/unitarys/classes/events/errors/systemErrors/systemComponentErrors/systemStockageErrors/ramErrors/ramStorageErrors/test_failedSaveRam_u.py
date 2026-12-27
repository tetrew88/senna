"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramStorageErrors.failedSaveRam import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSaveRam_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSaveRam

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSaveRam
    target = RamTarget()
    mothers = (FailedSaveSystemStockage, RamStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "ramStorageError",
        "event": "failed save ram",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed save ram error",
        "classDescription": "class contained all basic information/functinality of a failed save ram error"
    }
