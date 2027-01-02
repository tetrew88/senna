"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceLifeCycleErrors.failedUpdatePersonPreferenceTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdatePersonPreferenceTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdatePersonPreferenceTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdatePersonPreferenceTimeToLive
    target = PersonPreferenceTarget()
    mothers = (PersonPreferenceLifeCycleError,)
    defaultValues = {
        "eventType": "personPreferenceLifeCycleError",
        "event": "failed update person preference time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update person preference time to live error",
        "classDescription": "class contained all basic information/functinality of a failed update person preference time to live error"
    }
