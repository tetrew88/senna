"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modLifeCycleErrors.failedResetModTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedResetModTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedResetModTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedResetModTimeToLive
    target = ModTarget()
    mothers = (ModLifeCycleError,)
    defaultValues = {
        "eventType": "modLifeCycleError",
        "event": "failed reset mod time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed reset mod time to live error",
        "classDescription": "class contained all basic information/functinality of a failed reset mod time to live error"
    }
