"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramStorageErrors.failedRegisterRam import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRegisterRam_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRegisterRam

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRegisterRam
    target = RamTarget()
    mothers = (FailedRegisterSystemStockage, RamStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "ramStorageError",
        "event": "failed register ram",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed register ram error",
        "classDescription": "class contained all basic information/functinality of a failed register ram error"
    }
