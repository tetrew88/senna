"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationStorageErrors.failedRegisterPersonAuthorization import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRegisterPersonAuthorization_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRegisterPersonAuthorization

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRegisterPersonAuthorization
    target = PersonAuthorizationTarget()
    mothers = (PersonAuthorizationStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "personAuthorizationStorageError",
        "event": "failed register person authorization",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed register person authorization error",
        "classDescription": "class contained all basic information/functinality of a failed register person authorization error"
    }
