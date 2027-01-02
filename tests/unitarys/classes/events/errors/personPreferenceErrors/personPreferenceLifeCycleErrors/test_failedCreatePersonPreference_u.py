"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceLifeCycleErrors.failedCreatePersonPreference import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCreatePersonPreference_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCreatePersonPreference

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCreatePersonPreference
    target = PersonPreferenceTarget()
    mothers = (PersonPreferenceLifeCycleError,)
    defaultValues = {
        "eventType": "personPreferenceLifeCycleError",
        "event": "failed create person preference",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed create person preference error",
        "classDescription": "class contained all basic information/functinality of a failed create person preference error"
    }
