"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightStorageErrors.userRightStorageError import *
from tests.commons.commonTargetEventTests_u import *

class Test_userRightStorageError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserRightStorageError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserRightStorageError
    target = UserRightTarget()
    mothers = (ClassStorageError, UserRightError)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "userRightStorageError",
        "event": "user right storage error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of user right storage error",
        "classDescription": "class contained all basic information/functinality of all user right storage error of the core"
    }
