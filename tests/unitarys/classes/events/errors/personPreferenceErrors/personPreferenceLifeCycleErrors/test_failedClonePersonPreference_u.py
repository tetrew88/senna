"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceLifeCycleErrors.failedClonePersonPreference import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedClonePersonPreference_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedClonePersonPreference

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedClonePersonPreference
    target = PersonPreferenceTarget()
    mothers = (PersonPreferenceLifeCycleError,)
    defaultValues = {
        "eventType": "personPreferenceLifeCycleError",
        "event": "failed clone person preference",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed clone person preference error",
        "classDescription": "class contained all basic information/functinality of a failed clone person preference error"
    }
