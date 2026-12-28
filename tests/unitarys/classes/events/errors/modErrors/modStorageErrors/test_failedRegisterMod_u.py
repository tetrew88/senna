"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modStorageErrors.failedRegisterMod import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRegisterMod_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRegisterMod

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRegisterMod
    target = ModTarget()
    mothers = (ModStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "modStorageError",
        "event": "failed register mod",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed register mod error",
        "classDescription": "class contained all basic information/functinality of a failed register mod error"
    }
