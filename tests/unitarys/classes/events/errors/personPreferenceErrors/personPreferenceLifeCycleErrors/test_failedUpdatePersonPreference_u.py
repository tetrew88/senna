"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceLifeCycleErrors.failedUpdatePersonPreference import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdatePersonPreference_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdatePersonPreference

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdatePersonPreference
    target = PersonPreferenceTarget()
    mothers = (PersonPreferenceLifeCycleError,)
    defaultValues = {
        "eventType": "personPreferenceLifeCycleError",
        "event": "failed update person preference",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update person preference error",
        "classDescription": "class contained all basic information/functinality of a failed update person preference error"
    }
