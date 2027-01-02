"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceStateErrors.failedChangePersonPreferenceState import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangePersonPreferenceState_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangePersonPreferenceState

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangePersonPreferenceState
    target = PersonPreferenceTarget()
    mothers = (PersonPreferenceStateError,)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "personPreferenceStateError",
        "event": "failed change person preference state",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change person preference state error",
        "classDescription": "class contained all basic information/functinality of a failed change person preference state error"
    }
