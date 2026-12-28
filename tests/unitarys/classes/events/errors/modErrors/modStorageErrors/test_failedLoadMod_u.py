"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modStorageErrors.failedLoadMod import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLoadMod_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLoadMod

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLoadMod
    target = ModTarget()
    mothers = (ModStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "modStorageError",
        "event": "failed load mod",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed load mod error",
        "classDescription": "class contained all basic information/functinality of a failed load mod error"
    }
