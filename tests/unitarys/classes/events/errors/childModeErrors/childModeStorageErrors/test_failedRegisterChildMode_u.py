"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeStorageErrors.failedRegisterChildMode import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRegisterChildMode_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRegisterChildMode

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRegisterChildMode
    target = ChildModeTarget()
    mothers = (ChildModeStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "childModeStorageError",
        "event": "failed register child mode",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed register child mode error",
        "classDescription": "class contained all basic information/functinality of a failed register child mode error"
    }
