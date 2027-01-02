"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceStateErrors.failedLockPersonPreference import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLockPersonPreference_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLockPersonPreference

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLockPersonPreference
    target = PersonPreferenceTarget()
    mothers = (PersonPreferenceStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "personPreferenceStateError",
        "event": "failed lock person preference",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed lock person preference error",
        "classDescription": "class contained all basic information/functinality of a failed lock person preference error"
    }
