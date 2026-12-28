"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modStorageErrors.failedUnregisterMod import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnregisterMod_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnregisterMod

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnregisterMod
    target = ModTarget()
    mothers = (ModStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "modStorageError",
        "event": "failed unregister mod",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unregister mod error",
        "classDescription": "class contained all basic information/functinality of a failed unregister mod error"
    }
