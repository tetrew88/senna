"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeStorageErrors.failedSaveChildMode import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSaveChildMode_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSaveChildMode

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSaveChildMode
    target = ChildModeTarget()
    mothers = (ChildModeStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "childModeStorageError",
        "event": "failed save child mode",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed save child mode error",
        "classDescription": "class contained all basic information/functinality of a failed save child mode error"
    }
