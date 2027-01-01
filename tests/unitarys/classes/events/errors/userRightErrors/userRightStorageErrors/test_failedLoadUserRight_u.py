"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightStorageErrors.failedLoadUserRight import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLoadUserRight_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLoadUserRight

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLoadUserRight
    target = UserRightTarget()
    mothers = (UserRightStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "userRightStorageError",
        "event": "failed load user right",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed load user right error",
        "classDescription": "class contained all basic information/functinality of a failed load user right error"
    }
