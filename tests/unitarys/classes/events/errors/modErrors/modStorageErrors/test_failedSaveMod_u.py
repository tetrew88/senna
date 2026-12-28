"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modStorageErrors.failedSaveMod import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSaveMod_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSaveMod

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSaveMod
    target = ModTarget()
    mothers = (ModStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "modStorageError",
        "event": "failed save mod",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed save mod error",
        "classDescription": "class contained all basic information/functinality of a failed save mod error"
    }
