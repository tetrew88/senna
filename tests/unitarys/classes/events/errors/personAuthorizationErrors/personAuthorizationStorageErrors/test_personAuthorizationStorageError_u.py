"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationStorageErrors.personAuthorizationStorageError import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAuthorizationStorageError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAuthorizationStorageError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAuthorizationStorageError
    target = PersonAuthorizationTarget()
    mothers = (ClassStorageError, PersonAuthorizationError)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "personAuthorizationStorageError",
        "event": "person authorization storage error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of person authorization storage error",
        "classDescription": "class contained all basic information/functinality of all person authorization storage error of the core"
    }
