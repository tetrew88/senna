"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personStorageErrors.personStorageError import *
from tests.commons.commonTargetEventTests_u import *

class Test_personStorageError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonStorageError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonStorageError
    target = PersonTarget()
    mothers = (ClassStorageError, PersonError)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "personStorageError",
        "event": "person storage error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of person storage error",
        "classDescription": "class contained all basic information/functinality of all person storage error of the core"
    }
