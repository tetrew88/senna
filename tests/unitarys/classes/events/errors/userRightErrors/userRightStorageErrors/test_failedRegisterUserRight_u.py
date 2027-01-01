"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightStorageErrors.failedRegisterUserRight import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRegisterUserRight_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRegisterUserRight

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRegisterUserRight
    target = UserRightTarget()
    mothers = (UserRightStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "userRightStorageError",
        "event": "failed register user right",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed register user right error",
        "classDescription": "class contained all basic information/functinality of a failed register user right error"
    }
