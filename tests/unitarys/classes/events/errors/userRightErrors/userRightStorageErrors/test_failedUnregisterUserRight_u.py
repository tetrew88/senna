"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightStorageErrors.failedUnregisterUserRight import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnregisterUserRight_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnregisterUserRight

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnregisterUserRight
    target = UserRightTarget()
    mothers = (UserRightStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "userRightStorageError",
        "event": "failed unregister user right",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unregister user right error",
        "classDescription": "class contained all basic information/functinality of a failed unregister user right error"
    }
