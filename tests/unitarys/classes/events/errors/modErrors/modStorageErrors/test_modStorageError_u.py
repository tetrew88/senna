"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modStorageErrors.modStorageError import *
from tests.commons.commonTargetEventTests_u import *

class Test_modStorageError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModStorageError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModStorageError
    target = ModTarget()
    mothers = (ClassStorageError, ModError)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "modStorageError",
        "event": "mod storage error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of mod storage error",
        "classDescription": "class contained all basic information/functinality of all mod storage error of the core"
    }
