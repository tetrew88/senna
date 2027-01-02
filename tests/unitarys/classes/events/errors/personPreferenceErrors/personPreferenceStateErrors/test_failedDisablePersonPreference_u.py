"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceStateErrors.failedDisablePersonPreference import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDisablePersonPreference_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDisablePersonPreference

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDisablePersonPreference
    target = PersonPreferenceTarget()
    mothers = (PersonPreferenceStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "personPreferenceStateError",
        "event": "failed disable person preference",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed disable person preference error",
        "classDescription": "class contained all basic information/functinality of a failed disable person preference error"
    }
