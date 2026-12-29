"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userStorageErrors.failedSaveUser import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSaveUser_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSaveUser

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSaveUser
    target = UserTarget()
    mothers = (UserStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "userStorageError",
        "event": "failed save user",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed save user error",
        "classDescription": "class contained all basic information/functinality of a failed save user error"
    }
