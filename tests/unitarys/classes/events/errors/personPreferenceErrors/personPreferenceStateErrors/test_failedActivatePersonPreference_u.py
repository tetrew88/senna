"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceStateErrors.failedActivatePersonPreference import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedActivatePersonPreference_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedActivatePersonPreference

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedActivatePersonPreference
    target = PersonPreferenceTarget()
    mothers = (PersonPreferenceStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "personPreferenceStateError",
        "event": "failed activate person preference",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed activate person preference error",
        "classDescription": "class contained all basic information/functinality of a failed activate person preference error"
    }
