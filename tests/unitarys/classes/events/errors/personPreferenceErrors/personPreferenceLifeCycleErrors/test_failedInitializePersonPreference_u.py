"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceLifeCycleErrors.failedInitializePersonPreference import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInitializePersonPreference_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInitializePersonPreference

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInitializePersonPreference
    target = PersonPreferenceTarget()
    mothers = (PersonPreferenceLifeCycleError,)
    defaultValues = {
        "eventType": "personPreferenceLifeCycleError",
        "event": "failed initialize person preference",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed initialize person preference error",
        "classDescription": "class contained all basic information/functinality of a failed initialize person preference error"
    }
