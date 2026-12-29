"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userStorageErrors.userStorageError import *
from tests.commons.commonTargetEventTests_u import *

class Test_userStorageError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserStorageError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserStorageError
    target = UserTarget()
    mothers = (ClassStorageError, UserError)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "userStorageError",
        "event": "user storage error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of user storage error",
        "classDescription": "class contained all basic information/functinality of all user storage error of the core"
    }
