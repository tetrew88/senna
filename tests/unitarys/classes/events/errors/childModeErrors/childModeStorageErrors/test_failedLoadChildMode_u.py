"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeStorageErrors.failedLoadChildMode import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLoadChildMode_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLoadChildMode

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLoadChildMode
    target = ChildModeTarget()
    mothers = (ChildModeStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "childModeStorageError",
        "event": "failed load child mode",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed load child mode error",
        "classDescription": "class contained all basic information/functinality of a failed load child mode error"
    }
