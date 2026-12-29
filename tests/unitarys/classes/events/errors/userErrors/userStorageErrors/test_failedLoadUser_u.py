"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userStorageErrors.failedLoadUser import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLoadUser_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLoadUser

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLoadUser
    target = UserTarget()
    mothers = (UserStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "userStorageError",
        "event": "failed load user",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed load user error",
        "classDescription": "class contained all basic information/functinality of a failed load user error"
    }
