"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceStorageErrors.failedSavePersonPreference import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSavePersonPreference_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSavePersonPreference

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSavePersonPreference
    target = PersonPreferenceTarget()
    mothers = (PersonPreferenceStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "personPreferenceStorageError",
        "event": "failed save person preference",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed save person preference error",
        "classDescription": "class contained all basic information/functinality of a failed save person preference error"
    }
