"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessStorageErrors.failedRegisterPersonAccess import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRegisterPersonAccess_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRegisterPersonAccess

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRegisterPersonAccess
    target = PersonAccessTarget()
    mothers = (PersonAccessStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "personAccessStorageError",
        "event": "failed register person access",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed register person access error",
        "classDescription": "class contained all basic information/functinality of a failed register person access error"
    }
