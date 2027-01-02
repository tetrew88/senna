"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessStorageErrors.failedUnregisterPersonAccess import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnregisterPersonAccess_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnregisterPersonAccess

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnregisterPersonAccess
    target = PersonAccessTarget()
    mothers = (PersonAccessStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "personAccessStorageError",
        "event": "failed unregister person access",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unregister person access error",
        "classDescription": "class contained all basic information/functinality of a failed unregister person access error"
    }
