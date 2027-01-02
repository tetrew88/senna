"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeStorageErrors.failedUnregisterChildMode import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnregisterChildMode_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnregisterChildMode

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnregisterChildMode
    target = ChildModeTarget()
    mothers = (ChildModeStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "childModeStorageError",
        "event": "failed unregister child mode",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unregister child mode error",
        "classDescription": "class contained all basic information/functinality of a failed unregister child mode error"
    }
