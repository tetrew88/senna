"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessStorageErrors.failedLoadPersonAccess import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLoadPersonAccess_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLoadPersonAccess

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLoadPersonAccess
    target = PersonAccessTarget()
    mothers = (PersonAccessStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "personAccessStorageError",
        "event": "failed load person access",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed load person access error",
        "classDescription": "class contained all basic information/functinality of a failed load person access error"
    }
