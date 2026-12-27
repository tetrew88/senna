"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentStorageErrors.failedSaveSystemComponent import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSaveSystemComponent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSaveSystemComponent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSaveSystemComponent
    target = SystemComponentTarget()
    mothers = (SystemComponentStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "systemComponentStorageError",
        "event": "failed save system component",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed save system component error",
        "classDescription": "class contained all basic information/functinality of a failed save system component error"
    }
