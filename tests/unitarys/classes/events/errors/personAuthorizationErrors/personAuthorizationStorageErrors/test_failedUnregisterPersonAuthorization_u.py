"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationStorageErrors.failedUnregisterPersonAuthorization import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnregisterPersonAuthorization_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnregisterPersonAuthorization

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnregisterPersonAuthorization
    target = PersonAuthorizationTarget()
    mothers = (PersonAuthorizationStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "personAuthorizationStorageError",
        "event": "failed unregister person authorization",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unregister person authorization error",
        "classDescription": "class contained all basic information/functinality of a failed unregister person authorization error"
    }
