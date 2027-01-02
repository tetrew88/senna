"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceStorageErrors.personPreferenceStorageError import *
from tests.commons.commonTargetEventTests_u import *

class Test_personPreferenceStorageError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonPreferenceStorageError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonPreferenceStorageError
    target = PersonPreferenceTarget()
    mothers = (ClassStorageError, PersonPreferenceError)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "personPreferenceStorageError",
        "event": "person preference storage error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of person preference storage error",
        "classDescription": "class contained all basic information/functinality of all person preference storage error of the core"
    }
