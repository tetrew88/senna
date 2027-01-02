"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceStorageErrors.failedLoadPersonPreference import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLoadPersonPreference_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLoadPersonPreference

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLoadPersonPreference
    target = PersonPreferenceTarget()
    mothers = (PersonPreferenceStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "personPreferenceStorageError",
        "event": "failed load person preference",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed load person preference error",
        "classDescription": "class contained all basic information/functinality of a failed load person preference error"
    }
