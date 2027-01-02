"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessStorageErrors.failedSavePersonAccess import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSavePersonAccess_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSavePersonAccess

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSavePersonAccess
    target = PersonAccessTarget()
    mothers = (PersonAccessStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "personAccessStorageError",
        "event": "failed save person access",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed save person access error",
        "classDescription": "class contained all basic information/functinality of a failed save person access error"
    }
