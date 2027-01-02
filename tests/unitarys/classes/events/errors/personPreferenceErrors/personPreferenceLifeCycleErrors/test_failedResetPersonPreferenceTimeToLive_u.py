"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceLifeCycleErrors.failedResetPersonPreferenceTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedResetPersonPreferenceTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedResetPersonPreferenceTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedResetPersonPreferenceTimeToLive
    target = PersonPreferenceTarget()
    mothers = (PersonPreferenceLifeCycleError,)
    defaultValues = {
        "eventType": "personPreferenceLifeCycleError",
        "event": "failed reset person preference time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed reset person preference time to live error",
        "classDescription": "class contained all basic information/functinality of a failed reset person preference time to live error"
    }
