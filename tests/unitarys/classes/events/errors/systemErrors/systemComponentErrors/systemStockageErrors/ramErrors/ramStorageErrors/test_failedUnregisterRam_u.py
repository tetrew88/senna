"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramStorageErrors.failedUnregisterRam import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnregisterRam_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnregisterRam

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnregisterRam
    target = RamTarget()
    mothers = (FailedUnregisterSystemStockage, RamStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "ramStorageError",
        "event": "failed unregister ram",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unregister ram error",
        "classDescription": "class contained all basic information/functinality of a failed unregister ram error"
    }
