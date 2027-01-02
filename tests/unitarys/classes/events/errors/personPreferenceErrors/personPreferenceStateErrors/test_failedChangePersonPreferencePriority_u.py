"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceStateErrors.failedChangePersonPreferencePriority import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangePersonPreferencePriority_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangePersonPreferencePriority

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangePersonPreferencePriority
    target = PersonPreferenceTarget()
    mothers = (PersonPreferenceStateError,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "personPreferenceStateError",
        "event": "failed change person preference priority",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change person preference priority error",
        "classDescription": "class contained all basic information/functinality of a failed change person preference priority error"
    }
