"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceStorageErrors.failedRegisterPersonPreference import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRegisterPersonPreference_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRegisterPersonPreference

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRegisterPersonPreference
    target = PersonPreferenceTarget()
    mothers = (PersonPreferenceStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "personPreferenceStorageError",
        "event": "failed register person preference",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed register person preference error",
        "classDescription": "class contained all basic information/functinality of a failed register person preference error"
    }
