"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceStateErrors.failedUnlockPersonPreference import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnlockPersonPreference_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnlockPersonPreference

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnlockPersonPreference
    target = PersonPreferenceTarget()
    mothers = (PersonPreferenceStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "personPreferenceStateError",
        "event": "failed unlock person preference",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unlock person preference error",
        "classDescription": "class contained all basic information/functinality of a failed unlock person preference error"
    }
