"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userStorageErrors.failedUnregisterUser import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnregisterUser_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnregisterUser

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnregisterUser
    target = UserTarget()
    mothers = (UserStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "userStorageError",
        "event": "failed unregister user",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unregister user error",
        "classDescription": "class contained all basic information/functinality of a failed unregister user error"
    }
