"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationStorageErrors.failedLoadPersonAuthorization import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLoadPersonAuthorization_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLoadPersonAuthorization

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLoadPersonAuthorization
    target = PersonAuthorizationTarget()
    mothers = (PersonAuthorizationStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "personAuthorizationStorageError",
        "event": "failed load person authorization",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed load person authorization error",
        "classDescription": "class contained all basic information/functinality of a failed load person authorization error"
    }
