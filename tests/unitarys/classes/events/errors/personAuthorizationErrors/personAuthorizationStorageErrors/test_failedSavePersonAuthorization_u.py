"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationStorageErrors.failedSavePersonAuthorization import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSavePersonAuthorization_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSavePersonAuthorization

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSavePersonAuthorization
    target = PersonAuthorizationTarget()
    mothers = (PersonAuthorizationStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "personAuthorizationStorageError",
        "event": "failed save person authorization",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed save person authorization error",
        "classDescription": "class contained all basic information/functinality of a failed save person authorization error"
    }
