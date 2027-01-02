"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessStorageErrors.personAccessStorageError import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAccessStorageError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAccessStorageError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAccessStorageError
    target = PersonAccessTarget()
    mothers = (ClassStorageError, PersonAccessError)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "personAccessStorageError",
        "event": "person access storage error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of person access storage error",
        "classDescription": "class contained all basic information/functinality of all person access storage error of the core"
    }
