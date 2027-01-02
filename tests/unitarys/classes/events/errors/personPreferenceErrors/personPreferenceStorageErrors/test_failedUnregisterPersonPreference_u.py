"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceStorageErrors.failedUnregisterPersonPreference import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnregisterPersonPreference_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnregisterPersonPreference

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnregisterPersonPreference
    target = PersonPreferenceTarget()
    mothers = (PersonPreferenceStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "personPreferenceStorageError",
        "event": "failed unregister person preference",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unregister person preference error",
        "classDescription": "class contained all basic information/functinality of a failed unregister person preference error"
    }
