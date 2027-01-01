"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightStorageErrors.failedSaveUserRight import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSaveUserRight_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSaveUserRight

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSaveUserRight
    target = UserRightTarget()
    mothers = (UserRightStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "userRightStorageError",
        "event": "failed save user right",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed save user right error",
        "classDescription": "class contained all basic information/functinality of a failed save user right error"
    }
