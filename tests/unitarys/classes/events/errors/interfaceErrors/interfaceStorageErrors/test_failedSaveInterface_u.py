"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceStorageErrors.failedSaveInterface import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSaveInterface_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSaveInterface

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSaveInterface
    target = InterfaceTarget()
    mothers = (InterfaceStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "interfaceStorageError",
        "event": "failed save interface",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed save interface error",
        "classDescription": "class contained all basic information/functinality of a failed save interface error"
    }
