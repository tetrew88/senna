"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramStorageErrors.failedLoadRam import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLoadRam_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLoadRam

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLoadRam
    target = RamTarget()
    mothers = (FailedLoadSystemStockage, RamStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "ramStorageError",
        "event": "failed load ram",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed load ram error",
        "classDescription": "class contained all basic information/functinality of a failed load ram error"
    }
