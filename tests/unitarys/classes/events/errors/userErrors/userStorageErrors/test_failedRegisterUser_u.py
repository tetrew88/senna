"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userStorageErrors.failedRegisterUser import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRegisterUser_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRegisterUser

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRegisterUser
    target = UserTarget()
    mothers = (UserStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "userStorageError",
        "event": "failed register user",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed register user error",
        "classDescription": "class contained all basic information/functinality of a failed register user error"
    }
